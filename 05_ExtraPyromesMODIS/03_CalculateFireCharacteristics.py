#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 18:23:36 2025

@author: ebutler
"""



# Attempt to derive pyromes from AVHRR LT data 1982-2018
# Following methods of S.Archibald(2013)
# Now adapted for MODIS data

# Identifying & extracting metrics of fire characteristics from global remote sensing data
# Initial Stage

import cartopy.crs as ccrs
import matplotlib.pyplot as plt
import xarray as xr
import time
import matplotlib as mpl
import numpy as np
from sklearn.metrics import r2_score

for j in list(range(2,5)):

    period = j
    
    if period==1: # ignore
        t1, t2 =  '1982-01-01', '1993-12-01'
        affix = 'P1'
        
    if period==2:
        t1, t2 =  '2001-01-01', '2006-12-01'
        affix = 'P25'
    if period==3:
        t1, t2 =  '2007-01-01', '2018-12-01'
        affix = 'P3'
    if period==4:
        t1, t2 =  '2001-01-01', '2018-12-01'
        affix = 'ALLMODIS'
    
    
    # Set up timer
    start = time.time()
    
    # Open the long term AVHRR data, Burned Area 1982-2018
    MODISpath = "path_to_file/BA_New_ALLTIME.nc"
    MODISdata1 = xr.open_dataset(MODISpath)
    # open the firesize data
    pixpath = "path_to_file/FS7_FireSizes_1982-2018.nc" 
    pixel = xr.open_dataset(pixpath).rename({'x':'lon', 'y':'lat'})
    
    # Drop the extra dimension
    MODISdata1 = MODISdata1.burned_area
    # Time period
    MODISdata = MODISdata1.sel(time=slice(t1, t2))
    
    # Time taken:
    s1 = time.time()
    print('Time taken: ', round(s1-start, 2), 'seconds', ' (Initial phase)')
    
    #%% Part 1: Average Area Burned (AVHRRavgBA)
    
    # Take just the BA data
    AVHRRBA = MODISdata #['burned_area']
    # Calculate Annual BA for each cell
    AVHRRannualBA = AVHRRBA.groupby('time.year').sum('time')
    # Calculate average Annual BA for each cell
    AVHRRavgBA = AVHRRannualBA.mean('year')
    
    # Time taken:
    s2 = time.time()
    print('Time taken: ', round(s2-s1, 2), 'seconds', ' (Part 1: Average Area Burned)')
    
    #proportion
    AVHRRavgBAprop1 = AVHRRavgBA/(100)
    AVHRRavgBAprop = AVHRRavgBAprop1.where(AVHRRavgBAprop1>0)
    
    # colours
    cp = mpl.colors.ListedColormap(['white', 'khaki','gold', 'darkorange', 'orangered', 'darkred'])
    bounds = [0, 0.0001, 0.05, 0.1, 0.2, 0.5, 1]
    n1 = mpl.colors.BoundaryNorm(bounds, cp.N)
    
    # Plot
    ax = plt.axes([0.1, 0.1, 3, 2],projection=ccrs.PlateCarree())
    ax.coastlines()
    xr.plot.pcolormesh(AVHRRavgBAprop, cmap=cp, norm=n1)
    plt.title('Proportion area burned')
    plt.show()
    
    #%% Part 3: Fire Return Time (AVHRRcovBA)
    
    # Calculate standard deviation of Annual BA for each cell
    AVHRRstdBA = AVHRRannualBA.std('year', ddof=1)
    # Now Coefficient of Variance (sigma/mu) for each cell
    AVHRRcovBA = AVHRRstdBA/AVHRRavgBA
    AVHRRcovBA = AVHRRcovBA.rename('coeff_variance')
    print(AVHRRcovBA.max())
    
    a_val = 1.4
    b_val = 3.8
    c_val = 1
    d_val = -0.6
    alltime_covmax = 6
    
    #a_val = 0.6
    #b_val = 4.8
    #c_val = 1
    #d_val = 0.4
    #alltime_covmax = 6
  
    if period == 2:
        cov_max = round(6**0.5, 4)
    if period == 3:
        cov_max = round(12**0.5, 4)
    if period == 4:
        cov_max = round(18**0.5, 4)
        
    # remove the max covariance values
    #AVHRRcovmax = AVHRRcovBA.where(AVHRRcovBA<=cov_max).where(AVHRRcovBA>0)
    AVHRRcovmax = AVHRRcovBA.where(AVHRRcovBA>0)
    cov_scaled = AVHRRcovmax/cov_max
    AVHRRrt = a_val*np.exp(b_val*(cov_scaled)**c_val) + d_val
    
    # Time taken:
    s4 = time.time()
    print('Time taken: ', round(s4-s2, 2), 'seconds', ' (Part 3: Fire Return Time)')
    
    # colours
    cp3 = mpl.colors.ListedColormap(['white','magenta', 'red','lightsalmon', 'khaki', 'darkkhaki', 'powderblue','deepskyblue','navy'])
    bounds3 = [0, 0.0001, 1.0001, 2.0001, 5,10,20,30,50, 100]
    n3 = mpl.colors.BoundaryNorm(bounds3, cp3.N)
    
    # Plot
    ax = plt.axes([0.1, 0.1, 3, 2],projection=ccrs.PlateCarree())
    ax.coastlines()
    xr.plot.pcolormesh(AVHRRrt.round(), cmap=cp3, norm=n3)
    plt.title('Approximate fire return time')
    plt.show()
    
    #%% Part 4: Fire Size
    
    pixel_km = pixel.sel(time=slice(t1, t2))#*0.25
    nonzeroFS = pixel_km.where(pixel_km.firearea>0)
    limit4kFS = nonzeroFS.where(nonzeroFS.firearea<40000)
    firesize = limit4kFS.firearea.quantile(0.95, dim='time')
    
    AVHRRfs = firesize.rename('fire_size')
    AVHRRfs = AVHRRfs.assign_attrs(standard_name='fire_size', long_name='95th percentile of fire_size', units='km2')
    
    #%% Part 5: Length of Fire Season (AVHRRfsl)
    
    # Produce monthly climatology of BA for each cell
    AVHRRclimatologyBA = AVHRRBA.groupby('time.month').mean('time')
    # Calculate average BA/month, and take 80% as threshold
    AVHRRavgmonthBA = AVHRRclimatologyBA.mean('month')
    AVHRRthresholdBA = 0.8*AVHRRavgmonthBA
    # Mask where BA > threshold
    AVHRRfireseason = AVHRRclimatologyBA.where(AVHRRclimatologyBA > AVHRRthresholdBA, 0)
    AVHRRfireseason = AVHRRfireseason.where(AVHRRfireseason < 0.5, 1)
    # Count months of fire season (then relabel variables & attributes)
    AVHRRfsl = AVHRRfireseason.sum('month')
    AVHRRfsl = AVHRRfsl.where(AVHRRfsl>0)
    AVHRRfsl=AVHRRfsl.rename('fire_season')
    AVHRRfsl=AVHRRfsl.assign_attrs(standard_name='fire_season', long_name='length of fire_season', units='months')
    
    # Time taken:
    s6 = time.time()
    #print('Time taken: ', round(s6-s5, 2), 'seconds', ' (Part 5: Fire Season Length)')
    
    # colours
    cp5 = mpl.colors.ListedColormap(['white', 'darkgreen', 'limegreen', 'mediumspringgreen', 'cyan','deepskyblue', 'royalblue','darkblue', 'midnightblue'])
    bounds5 = [0, 0.0001, 1.001 ,2.001, 3.001,4.001,5.001,6.001,7.001,12]
    n5 = mpl.colors.BoundaryNorm(bounds5, cp5.N)
    
    # Plot
    ax = plt.axes([0.1, 0.1, 3, 2],projection=ccrs.PlateCarree())
    ax.coastlines()
    xr.plot.pcolormesh(AVHRRfsl, cmap=cp5, norm=n5)
    plt.title('Length of fire season (months)')
    plt.show()
    
    #%% Join Together
    
    outdata = xr.combine_by_coords([AVHRRfsl, AVHRRrt, AVHRRavgBAprop, AVHRRfs])
    
    print(outdata.min())
    print(outdata.mean())
    print(outdata.max())
    
    savepath = 'path_to_file/4characteristics_MODIS_{}_LafBD_FS7.nc'.format(affix)
    outdata.to_netcdf(savepath)
    

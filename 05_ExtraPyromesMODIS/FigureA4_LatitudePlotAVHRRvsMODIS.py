#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 13:42:59 2025

@author: ebutler
"""

import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
import matplotlib.patheffects as mpe
from scipy.ndimage import gaussian_filter1d
import time

pyromesmodispath = 'path_to_file/14PyromesAs5_Modis_LafBD_FS7.nc'
modis = xr.open_dataset(pyromesmodispath)
modis3 = modis.pP3c
print(modis)

pyromesavhrrpath = 'path_to_file/14PyromesAs5_Periods_Final.nc'
avhrr = xr.open_dataset(pyromesavhrrpath)
avhrr3 = avhrr.p3c
print(avhrr)

#%% Plot the 5 version

colourlist = ['firebrick', 'orange','yellow','dodgerblue','purple']
boundslist = np.linspace(0.5, 5.5, 6).tolist()
tickslist = np.linspace(1, 5, 5)
labelslist = ['py{}'.format(round(p)) for p in tickslist]

# colours
cp3 = mpl.colors.ListedColormap(colourlist)
bounds3 = boundslist
n3 = mpl.colors.BoundaryNorm(bounds3, cp3.N)

# Plot
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(modis.pP3c, cmap=cp3, norm=n3, add_colorbar=False)
plt.title('5 Pyromes MODIS P3')
plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
plt.show()

# Plot
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(avhrr.p3c, cmap=cp3, norm=n3, add_colorbar=False)
plt.title('5 Pyromes AVHRR P3')
plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
plt.show()

# Plot
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(modis.pALLMODISc, cmap=cp3, norm=n3, add_colorbar=False)
plt.title('5 Pyromes MODIS alltime')
plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
plt.show()

#%% Latitude plot both

typesA = ['F-py1', 'F-py2', 'F-py3', 'F-py4', 'F-py5']
typesM = ['M-py1', 'M-py2', 'M-py3', 'M-py4', 'M-py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
outline=mpe.withStroke(linewidth=19, foreground='black')

# change font sizes
axtick_font = 120
axlabel_font = 140
legend_font = 130

ax=plt.axes([0.1, 0.1, 8, 16])
#plt.title('Pyromes vs. Latitude for P1-P3 (Very Smoothed)', fontsize=20)
for i in list(range(0,5)):
    print(i)
    # Avhrr (solid line)
    datasmooth2 = gaussian_filter1d(avhrr3.where(avhrr3 == i+1).count('x'), sigma=30)
    plt.plot(datasmooth2, avhrr3.y, linewidth = 15, path_effects=[outline], linestyle='solid', label=typesA[i], color=cols[i])
    # Modis (dashd line)
    datasmooth1 = gaussian_filter1d(modis3.where(modis3 == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, modis3.y, linewidth = 15, path_effects=[outline], linestyle='dashed', label=typesM[i], color=cols[i])
    
    plt.xlim([-10,900])
h,l = ax.get_legend_handles_labels()
plt.legend(h, l, fontsize=legend_font)
plt.xlabel('Counts', fontsize=axlabel_font)
plt.ylabel('Latitude', fontsize=axlabel_font)
#plt.title('Period 3', fontsize=axlabel_font)
plt.xticks(fontsize=axtick_font)
plt.yticks(fontsize=axtick_font)
plt.grid()
plt.show()

#%% Latitude plot agreement

types = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
outline=mpe.withStroke(linewidth=19, foreground='black')

# change font sizes
axtick_font = 120
axlabel_font = 140
legend_font = 130

ax=plt.axes([0.1, 0.1, 8, 16])
#plt.title('Pyromes vs. Latitude for P1-P3 (Very Smoothed)', fontsize=20)
for i in list(range(0,5)):
    print(i)
    # Modis (solid line)
    datasmooth1 = gaussian_filter1d(modis3.where(modis3 == i+1).count('x'), sigma=30)
    datasmooth2 = gaussian_filter1d(avhrr3.where(avhrr3 == i+1).count('x'), sigma=30)
    newdatasmooth = datasmooth2 - datasmooth1
    plt.plot(newdatasmooth, avhrr3.y, linewidth = 15, path_effects=[outline], linestyle='solid', label=types[i], color=cols[i])
    plt.xlim([-500,550])
h,l = ax.get_legend_handles_labels()
plt.legend(h, l, fontsize=legend_font)
plt.xlabel('Density', fontsize=axlabel_font)
plt.ylabel('Latitude', fontsize=axlabel_font)
plt.title('Period 3: avhrr-modis', fontsize=axlabel_font)
plt.xticks(fontsize=axtick_font)
plt.yticks(fontsize=axtick_font)
plt.axvline(0, color='k')
plt.grid()
plt.show()


#%% Where do MODIS. AVHRR overlap & agree?

agreement = modis3.where(modis3 == avhrr3)
overlap = modis3.where(avhrr3>0)

# Plot
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(agreement, cmap=cp3, norm=n3, add_colorbar=False)
plt.title('5 Pyromes P3 Modis/Avhrr agreement')
plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
plt.show()

#%% Printout useful stats for MODIS vs AVHRR

print('Period 3')
print('    No. of MODIS pixels: ', modis3.count().values)
print('    No. of AVHRR pixels:', avhrr3.count().values)
print('No. of identical pixels: ', agreement.count().values)
print('  No. of overlap pixels: ', overlap.count().values)
print('Percentage of overlap in agreement:', round((agreement.count().values/overlap.count().values)*100,1), '%')
print(':')

for i in list(range(1,6)):
    modpy = modis3.where(modis3 == i).count().values
    avpy = avhrr3.where(avhrr3 == i).count().values
    ag = agreement.where(agreement==i).count().values
    print('Py',i,' percentage AVHRR:', round((avpy/avhrr3.count().values)*100, 1), '%')
    print('Py',i,' percentage MODIS:', round((modpy/modis3.count().values)*100, 1), '%')
    print('Py',i,' percentage of overlap agree:', round((ag/overlap.count().values)*100, 1), '%')
    print('.')
    
for i in list(range(1,6)):
    modpy = modis3.where(modis3 == i).count().values
    avpy = avhrr3.where(avhrr3 == i).count().values
    ag = agreement.where(agreement==i).count().values
    print('Py',i,' no. of pixels AVHRR:', avpy)
    print('Py',i,' no. of pixels MODIS:', modpy)
    print('Py',i,' no. of pixels in agree:', ag)
    print('.')


#%% 






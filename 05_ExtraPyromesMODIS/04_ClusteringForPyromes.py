#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 10:46:34 2025

@author: ebutler
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 14:12:07 2025

@author: ebutler
"""

import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import xarray as xr
import time
import matplotlib as mpl
import numpy as np
import scipy
from sklearn.metrics import r2_score
from sklearn.metrics import root_mean_squared_error
import math
import pandas as pd

from sklearn.mixture import GaussianMixture
from sklearn.utils.extmath import row_norms

refpath = 'path_to_file/4characteristics_PIXEL_FINAL2_AT.nc'

refdata = xr.open_dataset(refpath)

#%% Log nonlinear data

# Max. FireSize
refdata['fire_size'] = np.log(refdata.fire_size)
# Return Time
refdata['return_time'] = np.log(refdata.return_time)
# Proportion burned
refdata['burned_area'] = np.log(refdata.burned_area)

print('Refdata Printout (after log)')
print(refdata)
print(refdata.min())
print(refdata.mean())
print(refdata.max())

#%% Prepare data

## REFERENCE PERIOD
# make data an array with nan as nondata fill
ref_array_nans = refdata.to_array()
# stack coordinates for 2D array
ref_z_nans = ref_array_nans.stack(z=['x', 'y'])
# remove the nans (clustering not possible with nan)
ref_z = ref_z_nans.dropna(dim='z')
# convert to numpy & correct shape for GMM
ref_np_z = ref_z.values
ref_for_gmm = ref_np_z.transpose()
print(ref_for_gmm.shape)


#%% Clustering training with Alltime Reference period

t1 = time.time()

# number of pyromes to cluster into
nop = 14

gmmRef = GaussianMixture(n_components=nop, random_state=42, n_init=20).fit(ref_for_gmm)
ref_labels = gmmRef.predict(ref_for_gmm)

t2 = time.time()

print(t2-t1)

#%% Rearrage into properly geo-gridded data again

# REFERENCE
# strip z coordinate from input data
zvals = ref_z.coords['z'].values
ref_outputxr = xr.DataArray(ref_labels, coords={'z':zvals}, dims=['z'])
print(ref_outputxr)
# create stacked multi index in z to unstack for lon/lat coords
ref_outputxy = ref_outputxr.rename({'z':'lon_lat'})
ref_outputxy.coords['lon_lat'] = pd.MultiIndex.from_tuples(ref_outputxy.coords['lon_lat'].values, names=('x','y'))
ref_clusterxy = ref_outputxy.unstack('lon_lat')
# manipulate to give correct coordinates for mapping
ref_clustered = ref_clusterxy.reindex(y=list(reversed(ref_clusterxy.y)))
ref_clusteredplt = ref_clustered.T
ref_clustered_final = xr.DataArray(name='refc', data=ref_clusteredplt)
alltime_clusters = xr.combine_by_coords([ref_clustered_final])

#%% ###########################

# Now Repeat for the 3 Periods

###############################

#%% Loop across the periods

#dates = [['1982-01-01', '1993-12-01'], ['1995-01-01', '2006-12-01'], ['2007-01-01', '2018-12-01']]
dates = [['1982', '1993'], ['1995', '2006'], ['2007', '2018']]
suffixlist = ['P25', 'P3', 'ALLMODIS']

for i in suffixlist:
    
    # Saved Data
    periodpath = 'path_to_file/4characteristics_MODIS_{}_LafBD_FS7.nc'.format(i)
    perioddata1 = xr.open_dataset(periodpath).rename({'lon':'x', 'lat':'y'})
    
    # reorder variables
    #rt = perioddata1.return_time
    #perioddata = perioddata1.drop('return_time')
    rt = perioddata1.coeff_variance
    perioddata = perioddata1.drop('coeff_variance')
    perioddata['return_time'] = rt

    # Log nonlinear data
    # Max. FireSize
    perioddata['fire_size'] = np.log(perioddata.fire_size)
    # TEST
    #perioddata['fire_size'] = refdata.fire_size
    # Return Time
    perioddata['return_time'] = np.log(perioddata.return_time)
    # Proportion burned
    perioddata['burned_area'] = np.log(perioddata.burned_area)
    
    print('Perioddata Printout (after log) - Period', i)
    print(perioddata)
    print(perioddata.min())
    print(perioddata.mean())
    print(perioddata.max())
    
    # Prepare data
    # make data an array with nan as nondata fill
    period_array_nans = perioddata.to_array()
    # stack coordinates for 2D array
    period_z_nans = period_array_nans.stack(z=['x', 'y'])
    # remove the nans (clustering not possible with nan)
    period_z = period_z_nans.dropna(dim='z')
    # convert to numpy & correct shape for GMM
    period_np_z = period_z.values
    period_for_gmm = period_np_z.transpose()
    print(period_for_gmm.shape)
    
    # Perform clustering based on model from Ref
    period_labels = gmmRef.predict(period_for_gmm)
    
    # Rearrage into properly geo-gridded data again
    # strip z coordinate from input data
    zvalsp = period_z.coords['z'].values
    period_outputxr = xr.DataArray(period_labels, coords={'z':zvalsp}, dims=['z'])
    print(period_outputxr)
    # create stacked multi index in z to unstack for lon/lat coords
    period_outputxy = period_outputxr.rename({'z':'lon_lat'})
    period_outputxy.coords['lon_lat'] = pd.MultiIndex.from_tuples(period_outputxy.coords['lon_lat'].values, names=('x','y'))
    period_clusterxy = period_outputxy.unstack('lon_lat')
    # manipulate to give correct coordinates for mapping
    period_clustered = period_clusterxy.reindex(y=list(reversed(period_clusterxy.y)))
    period_clusteredplt = period_clustered.T
    period_clustered_final = xr.DataArray(name='p{}c'.format(i), data=period_clusteredplt)   
    
    if i ==1:
        alltime_clusters = xr.combine_by_coords([ref_clustered_final, period_clustered_final])
    else:
        alltime_clusters = xr.combine_by_coords([alltime_clusters, period_clustered_final])

#%% Save Data

saverpath = 'path_to_file/{}PyromesPixelsModis_Periods_LafBD_FS7.nc'.format(nop)
alltime_clusters.to_netcdf(saverpath)
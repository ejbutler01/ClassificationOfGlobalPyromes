#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: ebutler
"""

# Script to find the burned area of each fire in each cell

# imports
import xarray as xr 
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import time
import floodfill
import floodfill.algorithms.butlerNPassign
import numpy
import sys 
import os

print(sys.argv)
print(sys.argv[0])
yr=sys.argv[1]
print(f'Running floodfill for year {yr}')

# Paths to data
path = 'path_to_data'
pixpath = path + '/1982-2018_ESACCI-L3S_FIRE-BA-AVHRR-LTDR-fv1.1.nc'


# Load data
data = xr.open_dataset(pixpath).sel(time=slice('{}-01-01'.format(yr), '{}-12-01'.format(yr)))
dt = data.drop_vars('spatial_ref')

# preprep: BD and BA must exist
existbd = dt.where(dt.burn_date>0) 
data = existbd.where(existbd.burned_area>0)

# Split data and consider each year individually
scratchpath = 'path_to_file'
finalfirepath = scratchpath + '{}-ESACCI-L3S_FIRESIZE_t0.nc'

print('testing, testing')

sizeXR, fid = floodfill.run_algo(name='butlerNPassignFast', array=data, cut_off=0)
sizeXR.to_netcdf(finalfirepath.format(yr))

print(f'done year {yr}')    
    
#%% Open and accumulate files

#import glob

#scratchpathdata = scratchpath + '*nc'
#filelist = sorted(glob.glob(scratchpathdata))

# concat and then save as .nc 
#ds1 = xr.concat([xr.open_dataset(m, chunks=200) for m in filelist], dim='time')
#ds1.to_netcdf(firesizepath)
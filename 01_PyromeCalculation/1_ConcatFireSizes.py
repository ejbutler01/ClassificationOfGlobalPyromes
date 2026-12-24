#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr  8 13:59:07 2024

@author: ebutler
"""

# imports
import xarray as xr 
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import time
import numpy
import sys 
import os
import glob

#%% Concatenate pixel firesize data

st1 = time.time()

# Paths to data
scratchpath = 'path_to_file/firesize0day/'

outputpath2 = 'path_to_file/FIRESIZE_1982-2018_0day.nc'

#%%

# Get list of files in firesizeFast and order by year (name)
scratchpathdata = scratchpath + '*nc'
filelist = sorted(glob.glob(scratchpathdata))

# concat and then save as .nc 
ds1 = xr.concat([xr.open_dataset(m, chunks=200) for m in filelist], dim='time')
ds1.to_netcdf(outputpath2)
ds1.close()
print('concat done')
sp1 = time.time()
sec = round(sp1-st1)
print('time :', sec, '(sec) =', sec/60, '(min) =', sec/3600,'(hr)')

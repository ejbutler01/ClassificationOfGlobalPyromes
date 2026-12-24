#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 08:56:07 2025

@author: ebutler
"""


import xarray as xr
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
import matplotlib.patheffects as mpe
import time
import cartopy.crs as ccrs
import cartopy.feature as cf

blankpath = "path_to_file/{}-ALLREGIONS-MODIS.nc"

#%% Merge

ticker=0
for year in list(range(2001, 2019)):
    openpath = blankpath.format(year)
    opendata = xr.open_dataset(openpath)
    print(year)
    if ticker == 0:
        data1 = opendata
        ticker = ticker + 1
    else:
        data1 = xr.combine_by_coords([data1], combine_attrs='drop')
        
#%%

data1.to_netcdf(blankpath.format(2001_2018))       
        
        
        
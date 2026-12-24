#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 17:06:59 2025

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

blankpath = "path_to_file/BA_New_{}.nc"

#%% 

openpath = blankpath.format(2001)
opendata = xr.open_dataset(openpath)
print(opendata)
opendata2 = opendata.where(opendata.burn_date>0)

xr.plot.pcolormesh(opendata2.burn_date.isel(time=5))
plt.show()
        
#%% Merge

ticker=0
for year in list(range(2001, 2019)):
    openpath = blankpath.format(year)
    opendata = xr.open_dataset(openpath).drop('spatial_ref')
    print(year)
    if ticker == 0:
        opendata2 = opendata.where(opendata.burn_date>0)
        data1 = opendata2.rename({'burn_date': 'burned_area'})
        ticker = ticker + 1
    else:
        opendata2 = opendata.where(opendata.Burn_Date>0)
        opendata3 = opendata2.rename({'Burn_Date': 'burned_area'})
        data1 = xr.combine_by_coords([data1, opendata3], combine_attrs='drop')

#%%      
data1.to_netcdf(blankpath.format('ALLTIME'))
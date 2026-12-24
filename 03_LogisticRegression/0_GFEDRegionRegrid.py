#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 15:10:35 2026

@author: ebutler
"""

import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
import pandas as pd
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib as mpl

# Get Pyromes Data
pyromespath = "path_to_file/14PyromesAs5.nc"
pyromes = xr.open_dataset(pyromespath).rename({'x':'lon', 'y':'lat'})
print(pyromes)
# Get regions data
regionspath =  "path_to_file/GFED5.1_regional_mask.nc"
regions = xr.open_dataset(regionspath)
print(regions)

#%% Initial regions

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(regions.basis_regions)
plt.show()

#%% Regrid

regionregrid = regions.interp(lon=pyromes.lon, lat=pyromes.lat, method='nearest')

#%% Regridded regions

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(regionregrid.basis_regions, cmap=mpl.cm.tab20)
plt.show()

#%% Save

savepath = "path_to_file/GFED5.1_regional_mask_pixel.nc"
regionregrid.to_netcdf(savepath)
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 22 13:57:40 2025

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

nameslist = ['ALASKA', 'AMAZON', 'SAHEL', 'CANADA', 'R04', 'R05', 'R06', 'R07', 'R08',
             'R09', 'R10', 'R11', 'R12', 'R13', 'R14', 'R15', 'R15', 'R16', 'R17', 'R18', 
             'R19', 'R20', 'R22', 'R23', 'R24', 'R25', 'R26', 'R27', 'R28', 'R29']

blankpath = "path_to_file/{}-{}-MODIS.nc"

#%% Test existence first

for year in list(range(2001, 2019)):
    for name in nameslist:
        openpath = blankpath.format(year, name)
        opendata = xr.open_dataset(openpath)
        print(opendata)
        opendata.close()
        
#%% Merge

for year in list(range(2001, 2019)):
    ticker = 0
    for name in nameslist:
        openpath = blankpath.format(year, name)
        opendata = xr.open_dataset(openpath)
        opendata2 = opendata.where(opendata.firearea>0)
        print(year, name)
        if ticker == 0:
            data1 = opendata2
            ticker = ticker + 1
        else:
            #data1 = xr.merge([data1, opendata])
            data1 = data1.combine_first(opendata2)
            print(data1.count())
    
    data1.to_netcdf(blankpath.format(year, 'ALLREGIONS_F'))
        


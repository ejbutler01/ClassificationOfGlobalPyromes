#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jan  8 14:46:02 2025

@author: ebutler
"""

import xarray as xr
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import time
import floodfill
import floodfill.algorithms.butlerNPassignMODIS2
import sys
import pickle

pathtodata = "path_to_data"
folderpath = 'path_for_output'

path_to_regionsfile = "path_to_file" + '/regions_dataframe.pkl'
modispath = pathtodata + "/Burn_Date.86400.43200.{}.nc"


# Print Inputs from sbatch
print('sys.argv[0]',sys.argv[0])
print('sys.argv[1]',sys.argv[1])
jobidx = int(sys.argv[1])

#%%
t1 = time.time()

jobcodelist = ['test']
# from sbatch jobarray id to yr & regionno
for i in list(range(0, 29)):
    for j in list(range(2001, 2019)):
        jobcode = '{}_{}'.format(j, i)
        jobcodelist.append(jobcode)
        
thisjobcode = jobcodelist[jobidx] 
yr = int(thisjobcode[0:4])
regidx = int(thisjobcode[5:])
yrstring = thisjobcode[0:4]
print(yr, regidx)

time.sleep(10)

print('floodfill start for ', yr, regidx)

# Get the region name, number, and coords from dictionary
with open(path_to_regionsfile, 'rb') as f:
    regiodf = pickle.load(f)
regname, EL, WL, NL, SL = regiodf.iloc[regidx]
regno = regiodf.index[regidx]
print(yr, regname)

# open the right part of the dataset
data = xr.open_dataset(modispath.format(yr)).sel(longitude=slice(EL, WL), latitude=slice(NL, SL))

print(data)

#%%

# for current version of floodfill algo (output FS only)
firesizes = floodfill.run_algo(name='butlerNPassignMODIS_varyr', array=data, cut_off=2, inputyr=yr)

#%%

# Save as netcdf path
firesizepath = folderpath + '{}-R{}-MODIS.nc'
finalfirepath = firesizepath.format(yr, regno)

print('testing, testing (saving)')

# save
firesizes.to_netcdf(finalfirepath.format(yr, regname))

print('done')

t2 = time.time()
print(round(t2-t1, 2))
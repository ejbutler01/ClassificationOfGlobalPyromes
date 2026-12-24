#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jul 29 12:04:37 2025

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

path = 'path_to_file/14PyromesAs5_Periods_Final.nc'
data = xr.open_dataset(path)
print(data)

#%% Calculate transitions

constant = data.where(((data.p1c>0) & (data.p2c>0) & (data.p3c>0)))

p1 = constant.p1c
p2 = constant.p2c*5
p3 = constant.p3c*25

trans = p1 + p2 + p3

#%% Save Transitions

trans1 = trans.to_dataset(name='Type')
trans1.to_netcdf('path_to_file/14PyromesAs5_Transitions_Final.nc')

#%% Plot transitions

stable = [31, 62, 93, 124, 155]

increase = [32,33,34,35,37,38,39,40,43,44,45,49,50,55,
            63,64,65,68,69,70,74,75,80,
            94,95,99,100,105, 125,130]

decrease = [56,61, 81,86,87,91,92,
            106,111,112,116,117,118,121,122,123,
            131,136,137,141,142,143,146,147,148,149,151,152,153,154]

neither = [36,41,42,46,47,48,51,52,53,54,
           57,58,59,60,66,67,71,72,73,76,77,78,79,
           82,83,84,85,88,89,90,96,97,98,101,102,103,104,
           107,108,109,110,113,114,115,119,120,126,127,128,129,
           132,133,134,135,138,139,140,144,145,150]

#%% Plot the Transitions

stablepix = trans.where(trans.isin(stable)==True)

clabels = ['Py1', 'Py2', 'Py3', 'Py4', 'Py5']
cticks = [15.5, 46.5, 77.5, 108.5, 139.5, 170.5]
ccols = ['firebrick', 'orange', 'yellow', 'dodgerblue', 'purple']
cp3 = mpl.colors.ListedColormap(ccols)
bounds3 = cticks
n3 = mpl.colors.BoundaryNorm(bounds3, cp3.N)

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(trans.where(trans.isin(stable)==True), cmap=cp3, norm=n3, add_colorbar=False)
plt.colorbar(cax, ticks=stable).ax.set_yticklabels(clabels)
plt.title('Stable Regions')
plt.show()

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans.isin(increase)==True), cmap=mpl.cm.jet_r)
plt.title('Increasing Regions')
plt.show()

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans.isin(decrease)==True), cmap=mpl.cm.jet_r)
plt.title('Decreasing Regions')
plt.show()

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans.isin(neither)==True), cmap=mpl.cm.jet_r)
plt.title('Oscillating Regions')
plt.show()

#%% Plot all together

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans.isin(stable)==True), cmap=mpl.cm.Greens, vmin=-200, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans.isin(decrease)==True), cmap=mpl.cm.Blues, vmin=-200, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans.isin(increase)==True), cmap=mpl.cm.Reds, vmin=-200, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans.isin(neither)==True), cmap=mpl.cm.spring, vmin=-200, add_colorbar=False)
plt.title('Pyrome Transitions (Green: stable, Red: increase, Blue: decrease, Yellow: oscillate)')
plt.show()

#%% Most common types of transition

tc = trans.count().values
print('Total Pixels:', tc)

# Each stable pixels
i=0
for n in stable:
    i=i+1
    c = trans.where(trans==n).count().values
    perc = round((c/tc)*100,1)
    print('Stable Py{}:'.format(i), c, '({}% of total globe)'.format(perc))

print(':')
# for increase pixels
for n in increase:
    c = trans.where(trans==n).count().values
    perc = round((c/tc)*100,1)
    print('Increasing (Type {}):'.format(n), c, '({}% of total globe)'.format(perc))

print(':')    
# for decrease pixels
for n in decrease:
    c = trans.where(trans==n).count().values
    perc = round((c/tc)*100,1)
    print('Decreasing (Type {}):'.format(n), c, '({}% of total globe)'.format(perc))

print(':')    
# for oscillating pixels
for n in neither:
    c = trans.where(trans==n).count().values
    perc = round((c/tc)*100,1)
    print('Oscillating (Type {}):'.format(n), c, '({}% of total globe)'.format(perc))

#%% Plot interesting transitions

#%% DECREASING
# Py2 -> Py4
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 112), cmap=mpl.cm.bwr, vmin=112, vmax=122, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans == 122), cmap=mpl.cm.bwr,  vmin=112, vmax=122, add_colorbar=False)
plt.title('Transitions Py2 -> Py4')
plt.show()

# Py2 -> Py5
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 137), cmap=mpl.cm.bwr, vmin=137, vmax=152, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans == 152), cmap=mpl.cm.bwr,  vmin=137, vmax=152, add_colorbar=False)
plt.title('Transitions Py2 -> Py5')
plt.show()

# Py2 -> Py4 -> Py5
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 147), cmap=mpl.cm.bwr, vmin=112, vmax=147, add_colorbar=False)
plt.title('Transitions Py2 -> Py4 -> Py5')
plt.show()


#%% INCREASING
# Py4 -> Py2
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 64), cmap=mpl.cm.bwr, vmin=64, vmax=74, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans == 74), cmap=mpl.cm.bwr,  vmin=64, vmax=74, add_colorbar=False)
plt.title('Transitions Py4 -> Py2')
plt.show()

# Py2 -> Py1
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 32), cmap=mpl.cm.bwr, vmin=32, vmax=37, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans == 37), cmap=mpl.cm.bwr,  vmin=32, vmax=37, add_colorbar=False)
plt.title('Transitions Py2 -> Py1')
plt.show()

# Py5 -> Py4 -> Py2
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 75), cmap=mpl.cm.bwr, vmin=75, vmax=147, add_colorbar=False)
plt.title('Transitions Py5 -> Py4 -> Py2')
plt.show()

#%% OSCILLATING
# Py4 <-> Py2
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(trans.where(trans == 72), cmap=mpl.cm.bwr, vmin=72, vmax=114, add_colorbar=False)
xr.plot.pcolormesh(trans.where(trans == 114), cmap=mpl.cm.bwr,  vmin=72, vmax=114, add_colorbar=False)
plt.title('Transitions Py4 <-> Py2')
plt.show()

#%% Pyrome 5 decrease NH

py5p2 = data.p2c.where(data.p2c==5).count().values

print('Total Global py5 Period 2:', py5p2)
print('Total Global py5 Period 3:', data.p3c.where(data.p3c==5).count().values)

nh = data.sel(y=slice(40,70))

# where is py5 in p2 and then unclass. in py3

nh5p2 = nh.p2c.where(nh.p2c==5).count().values
nh5p3 = nh.p3c.where(nh.p3c==5).count().values

print(nh5p2, nh5p3)

decrease5 = nh5p2 - nh5p3

print('Decrease in pixels in py5 in NH:', decrease5)
print('Percentage reduction contribution for py5 period 2 into period 3:', round((decrease5/py5p2)*100, 2), '%')

p2 = 2256730

print('Contribution to global decrease:', round((decrease5/p2)*100, 2), '%')

#%% Size of 'trans' vs. everything else

# all classifyable points will be in 'refc' - alltime
allpts = data.refc.count().values
tpts = trans.count().values

print('Total points available:', allpts)
print('Total transition/stable points:', tpts)
print('Proportion in all 3 periods:', round((tpts/allpts)*100, 2), '%')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Apr 21 14:44:43 2026

@author: ebutler
"""

import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
import matplotlib.patheffects as mpe
import time
from scipy.ndimage import gaussian_filter1d
from xhistogram.xarray import histogram

# Get Pyromes Data
pyromespath = "path_to_file/14PyromesAs5.nc"
pyromes = xr.open_dataset(pyromespath).rename({'x':'lon', 'y':'lat'})
print(pyromes)

# Get Population data
# Get population density data
pdpath = "path_to_file/Population_1982_2017_PixelGrid_Mean.nc"
pdens = xr.open_dataset(pdpath).drop_dims('bnds').mean('time')
print(pdens)

# Get GDP data
gdppath = "path_to_file/GDP_1990_2018_PixelGrid_Interpolated_Mean.nc"
gdp = xr.open_dataset(gdppath).drop_dims('bnds').mean('time')
print(gdp)

#%% Bins population density

for i in list(range(0,5)):

    pdensx = pdens.popd.where(pyromes.refc == i+1)
    
    pdenscom = pdensx.expand_dims(pyrome=[i+1])
    if i == 0:
        pdenscombined = pdenscom
    else:
        pdenscombined = xr.concat([pdenscombined, pdenscom], 'pyrome')

print(pdenscombined)

pdensmidx = pdenscombined.stack(zed=('lon', 'lat'))
pdenscombi2d = pdensmidx.drop_vars(['lon', 'lat'])

binxp = [np.linspace(0,100000, 10000000)]

dataSelect = pdenscombi2d.sel(pyrome=1)
dataSort = dataSelect.sortby(dataSelect, ascending=True)
dataRound = dataSort.round(1)
dataStrip = dataRound.dropna('zed')
dataXp = dataStrip.drop_duplicates('zed',keep='first')

binnedpop = histogram(dataStrip, dim=['zed'], bins=dataXp.values)
print(binnedpop)

#%% Bins GDP

for i in list(range(0,5)):

    gdpx = gdp.gdp.where(pyromes.refc == i+1)
    
    gdpcom = gdpx.expand_dims(pyrome=[i+1])
    if i == 0:
        gdpcombined = gdpcom
    else:
        gdpcombined = xr.concat([gdpcombined, gdpcom], 'pyrome')

print(gdpcombined)

gdpmidx = gdpcombined.stack(zed=('lon', 'lat'))
gdpcombi2d = gdpmidx.drop_vars(['lon', 'lat'])

binxg = [np.linspace(0,10000000, 100000000)]

dataSelect1 = gdpcombi2d.sel(pyrome=1)
dataSort1 = dataSelect1.sortby(dataSelect1, ascending=True)
dataRound1 = dataSort1.round(1)
dataStrip1 = dataRound1.dropna('zed')
dataXg = dataStrip1.drop_duplicates('zed',keep='first')

binnedgdp = histogram(dataStrip1, dim=['zed'], bins=dataXg.values)
print(binnedgdp)

#%% Plot

outline=mpe.withStroke(linewidth=5, foreground='black')
pylabels = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']

fig, axs = plt.subplots(ncols=2, nrows=1, figsize=(30,15))
# change font sizes
axtick_font = 30
axlabel_font = 35
legend_font = 30
title_font = 40

# Plot Population density
print('pd')
for i in list(range(0,5)):
    print(i)
    dataSelect = pdenscombi2d.sel(pyrome=i+1)
    dataSort = dataSelect.sortby(dataSelect, ascending=True)
    dataStrip = dataSort.dropna('zed')
   # dataCount = 
    dataX = dataStrip.drop_duplicates('zed', keep='first')
    binned = histogram(dataStrip, dim=['zed'], bins=binxp)
    binnedadj = (binned/len(dataX))*100
    binnedcumsum = binnedadj.cumsum()

    axs[0].plot(binxp[0][1:], binnedcumsum,  linewidth = 4, path_effects=[outline], label=pylabels[i], color=cols[i])

axs[0].set_ylim([0,102])
axs[0].legend(fontsize=legend_font)
#axs[0]scale('log')
#axs[0].xscale('log')
#axs[0].set_xlim([-0.1, 350])
axs[0].set_xlim([0.01, 1000])
axs[0].set_xscale('log')
axs[0].grid()
axs[0].tick_params(axis='both', which='major',labelsize=axtick_font)
axs[0].set_xlabel('Population Density (people/$km^2$)', fontsize=axlabel_font)
axs[0].set_ylabel('Cumulative Percentage', fontsize=axlabel_font)
axs[0].set_title('a)', fontsize=title_font, loc='left')

# Plot GDP
print('gdp')
for i in list(range(0,5)):
    print(i)
    dataSelect = gdpcombi2d.sel(pyrome=i+1)
    dataSort = dataSelect.sortby(dataSelect, ascending=True)
    dataStrip = dataSort.dropna('zed')
   # dataCount = 
    dataX = dataStrip.drop_duplicates('zed', keep='first')
    binned = histogram(dataStrip, dim=['zed'], bins=binxg)
    binnedadj = (binned/len(dataX))*100
    binnedcumsum = binnedadj.cumsum()

    plt.plot(binxg[0][1:], binnedcumsum,  linewidth = 4, path_effects=[outline], label=pylabels[i], color=cols[i])

axs[1].set_ylim([0, 102])
axs[1].legend(fontsize=legend_font)
#axs[1].yscale('log')
axs[1].set_xscale('log')
axs[1].set_xlim([1, 1e7])
axs[1].tick_params(axis='both', which='major',labelsize=axtick_font)
axs[1].set_xlabel('GDP (dollars PPP)', fontsize=axlabel_font)
axs[1].set_ylabel('Cumulative Percentage', fontsize=axlabel_font)
#axs[1].set_xticks(fontsize=axtick_font)
#axs[1].set_yticks(fontsize=axtick_font)
axs[1].grid()
axs[1].set_title('b)', fontsize=title_font, loc='left')

plt.show()

#%%

#%% Bins for 14

pypath14 = 'path_to_file/14PyromesOrdered.nc'
pyromes14 = xr.open_dataset(pypath14).rename({'x':'lon', 'y':'lat'})
print(pyromes14)
pyrome=pyromes14.refc

pynumbers = [11,12,13, 21,22, 31,32,33,34, 41,42,43, 51,52]


for i in list(range(0,14)):
    n = pynumbers[i]
    pdensx = pdens.popd.where(pyromes14.refc == n)
    
    pdenscom = pdensx.expand_dims(pyrome=[n])
    if i == 0:
        pdenscombined = pdenscom
    else:
        pdenscombined = xr.concat([pdenscombined, pdenscom], 'pyrome')

print(pdenscombined)

pdensmidx = pdenscombined.stack(zed=('lon', 'lat'))
pdenscombi2d = pdensmidx.drop_vars(['lon', 'lat'])


for i in list(range(0,14)):
    n = pynumbers[i]
    gdpx = gdp.gdp.where(pyromes14.refc == n)
    
    gdpcom = gdpx.expand_dims(pyrome=[n])
    if i == 0:
        gdpcombined = gdpcom
    else:
        gdpcombined = xr.concat([gdpcombined, gdpcom], 'pyrome')

print(gdpcombined)

gdpmidx = gdpcombined.stack(zed=('lon', 'lat'))
gdpcombi2d = gdpmidx.drop_vars(['lon', 'lat'])

#%% Plot for the 14 pyromes 

# Get Pyromes Data
pypath14 = 'path_to_file/14PyromesOrdered.nc'
pyromes14 = xr.open_dataset(pypath14).rename({'x':'lon', 'y':'lat'})
print(pyromes14)
pyrome=pyromes14.refc

pylabels = ['1a','1b','1c', '2a','2b', '3a','3b','3c','3d', '4a','4b','4c', '5a','5b']
cols = ['firebrick', 'firebrick', 'firebrick',  'orange', 'orange', 
        'yellow', 'yellow', 'yellow', 'yellow', 
        'dodgerblue','dodgerblue','dodgerblue', 'purple','purple']
pynumbers = [11,12,13, 21,22, 31,32,33,34, 41,42,43, 51,52]

outline=mpe.withStroke(linewidth=5, foreground='black')
fig, axs = plt.subplots(ncols=2, nrows=1, figsize=(30,15))
# change font sizes
axtick_font = 30
axlabel_font = 35
legend_font = 30
title_font = 40

# Plot Population density
print('pd')
for i in list(range(0,14)):
    print(i)
    n = pynumbers[i]
    dataSelect = pdenscombi2d.sel(pyrome=n)
    dataSort = dataSelect.sortby(dataSelect, ascending=True)
    dataStrip = dataSort.dropna('zed')
   # dataCount = 
    dataX = dataStrip.drop_duplicates('zed', keep='first')
    binned = histogram(dataStrip, dim=['zed'], bins=binxp)
    binnedadj = (binned/len(dataX))*100
    binnedcumsum = binnedadj.cumsum()
    
    if float(str(n)[1]) == 1:
        ls = 'solid'
    if float(str(n)[1]) == 2:
        ls = 'dashdot'
    if float(str(n)[1]) == 3:
        ls = 'dashed'
    if float(str(n)[1]) == 4:
        ls = 'dotted'

    axs[0].plot(binxp[0][1:], binnedcumsum, linestyle=ls, linewidth = 4, path_effects=[outline], label=pylabels[i], color=cols[i])

axs[0].set_ylim([0,102])
axs[0].legend(fontsize=legend_font)
#axs[0]scale('log')
#axs[0].xscale('log')
#axs[0].set_xlim([-0.1, 350])
axs[0].set_xlim([0.01, 1000])
axs[0].set_xscale('log')
axs[0].grid()
axs[0].tick_params(axis='both', which='major',labelsize=axtick_font)
axs[0].set_xlabel('Population Density (people/$km^2$)', fontsize=axlabel_font)
axs[0].set_ylabel('Cumulative Percentage', fontsize=axlabel_font)
axs[0].set_title('a)', fontsize=title_font, loc='left')

# Plot GDP
print('gdp')
for i in list(range(0,14)):
    print(i)
    n = pynumbers[i]
    dataSelect = gdpcombi2d.sel(pyrome=n)
    dataSort = dataSelect.sortby(dataSelect, ascending=True)
    dataStrip = dataSort.dropna('zed')
   # dataCount = 
    dataX = dataStrip.drop_duplicates('zed', keep='first')
    binned = histogram(dataStrip, dim=['zed'], bins=binxg)
    binnedadj = (binned/len(dataX))*100
    binnedcumsum = binnedadj.cumsum()
    
    if float(str(n)[1]) == 1:
        ls = 'solid'
    if float(str(n)[1]) == 2:
        ls = 'dashdot'
    if float(str(n)[1]) == 3:
        ls = 'dashed'
    if float(str(n)[1]) == 4:
        ls = 'dotted'

    plt.plot(binxg[0][1:], binnedcumsum, linestyle=ls,  linewidth = 4, path_effects=[outline], label=pylabels[i], color=cols[i])

axs[1].set_ylim([0, 102])
axs[1].legend(fontsize=legend_font)
#axs[1].yscale('log')
axs[1].set_xscale('log')
axs[1].set_xlim([1, 1e7])
axs[1].tick_params(axis='both', which='major',labelsize=axtick_font)
axs[1].set_xlabel('GDP (dollars PPP)', fontsize=axlabel_font)
axs[1].set_ylabel('Cumulative Percentage', fontsize=axlabel_font)
#axs[1].set_xticks(fontsize=axtick_font)
#axs[1].set_yticks(fontsize=axtick_font)
axs[1].grid()
axs[1].set_title('b)', fontsize=title_font, loc='left')

plt.show()
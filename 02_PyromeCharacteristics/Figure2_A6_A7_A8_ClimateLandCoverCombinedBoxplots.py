#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:14:13 2026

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

# Precipitation
meanpath = "path_to_file/t2m_Pixel1982_2018_MeanAnnualMean.nc"
tempmean= xr.open_dataset(meanpath).drop_dims('bnds').mean('time')
print(tempmean)
maxpath = "path_to_file/t2m_Pixel1982_2018_MeanAnnualMaxMonth.nc"
tempmax = xr.open_dataset(maxpath).drop_dims('bnds').mean('time').rename({'t2mmax':'t2m'})
print(tempmax)
minpath = "path_to_file/t2m_Pixel1982_2018_MeanAnnualMinMonth.nc"
tempmin = xr.open_dataset(minpath).drop_dims('bnds').mean('time')
print(tempmin)
#temprange = tempmax.rename({'t2mmax':'t2m'})-tempmin
temprange = tempmax-tempmin
print(temprange)

# Precipitation
sumpath = "path_to_file/tp_Pixel1982_2018_MeanAnnualSum.nc"
precipsum = xr.open_dataset(sumpath).drop_dims('bnds').mean('time')
print(precipsum)
maxpath = "path_to_file/tp_Pixel1982_2018_MeanAnnualMaxMonth.nc"
precipmax = xr.open_dataset(maxpath).drop_dims('bnds').mean('time')
print(precipmax)
minpath = "path_to_file/tp_Pixel1982_2018_MeanAnnualMinMonth.nc"
precipmin = xr.open_dataset(minpath).drop_dims('bnds').mean('time')
print(precipmin)
preciprange = precipmax-precipmin
print(preciprange)

# Get FWI data
meanpath = "path_to_file/FWI_1982_2018_PixelMean.nc"
fwimean = xr.open_dataset(meanpath).drop_dims('bnds').mean('time')
print(fwimean)
maxpath = "path_to_file/FWI_1982_2018_PixelMeanYearMax.nc"
fwimax = xr.open_dataset(maxpath).drop_dims('bnds').mean('time')
print(fwimax)
mmmpath = "path_to_file/FWI_1982_2018_PixelMeanYearMonMaxMean.nc"
fwimmm = xr.open_dataset(mmmpath).drop_dims('bnds').mean('time')
print(fwimmm)

# Get Pyromes Data
pypath = 'path_to_file/14PyromesAs5.nc'
pyromes = xr.open_dataset(pypath).rename({'x':'lon', 'y':'lat'})
print(pyromes)

# Get PFT data
pftpath = 'path_to_file/LC_Pixel1992_2018_mean.nc'
pftdata = xr.open_dataset(pftpath)
pft = pftdata.drop_vars(['WATER_INLAND', 'WATER_OCEAN', 'LAND'])
print(pft)

pft = pft.mean('time')

pylabels = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
quantls = [0.05, 0.25, 0.5, 0.75, 0.95]


#%% Rename some variables

pft = pft.rename({'TREES-NE':'trees_ne', 'TREES-ND':'trees_nd', 'TREES-BE':'trees_be', 'TREES-BD':'trees_bd',
                  'SHRUBS-NE':'shrubs_ne', 'SHRUBS-ND':'shrubs_nd', 'SHRUBS-BE':'shrubs_be', 
                  'SHRUBS-BD':'shrubs_bd', 'GRASS-MAN':'grass_man', 'GRASS-NAT':'grass_nat'})

#%% Restructure PFTs to group trees/shrubs

water = pft.WATER.to_dataset(name='water')
bare = pft.BARE.to_dataset(name='bare')
urban = pft.BUILT.to_dataset(name='urban')
managed = pft.grass_man.to_dataset(name='managed')
grass = pft.grass_nat.to_dataset(name='grass')
shrubs = (pft.shrubs_bd + pft.shrubs_be + pft.shrubs_nd + pft.shrubs_ne).to_dataset(name='shrubs')
trees = (pft.trees_bd + pft.trees_be + pft.trees_nd + pft.trees_ne).to_dataset(name='trees')
snowice = pft.SNOWICE.to_dataset(name='snowice')

pftgrouped = xr.combine_by_coords([bare, grass, managed, shrubs, snowice, trees, urban, water])

#%% 

pylabels = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
quantls = [0.05, 0.25, 0.5, 0.75, 0.95]

fig, axs = plt.subplots(ncols=4, nrows=2, figsize=(40,20))
#plt.suptitle('Pyrome Land Cover', fontsize=30)
plt.setp(axs, xticks=[1,2,3,4,5], xticklabels=pylabels)

# Temperature MEan
j,k = 0,0
axs[j,k].grid()
for i in list(range(0,5)):
    tempstat = tempmean.t2mmean.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('MAT ($\degree$C)', fontsize=25)
    axs[j,k].set_title('a)', loc='left', fontsize=28)

# Temperature Range
j,k = 0,1
axs[j,k].grid()
print('temp. range')
for i in list(range(0,5)):
    tempstat = temprange.t2m.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('$\Delta$ T ($\degree$C)', fontsize=25)
    axs[j,k].set_title('b)', loc='left', fontsize=28)

# Precipitation MEan
j,k = 0,2
axs[j,k].grid()
print('precipitation sum')
for i in list(range(0,5)):
    tempstat = precipsum.tpsum.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ.round(4))
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('MAP (mm)', fontsize=25)
    axs[j,k].set_title('c)', loc='left', fontsize=28)

# Precipitation Range
j,k = 0,3
axs[j,k].grid()
print('precipitation range')
for i in list(range(0,5)):
    tempstat = preciprange.tp.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ.round(4))
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('$\Delta$ P (mm)', fontsize=25)
    axs[j,k].set_title('d)', loc='left', fontsize=28)
    
# FWI MMM
j,k = 1,0
axs[j,k].grid()
print('fwi mmm')
for i in list(range(0,5)):
    tempstat = fwimmm.fwimmm.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('FWImax (-)', fontsize=25)
    axs[j,k].set_title('e)', loc='left', fontsize=28)
    
# managed grass
j,k = 1,1
axs[j,k].grid()
print('man grass')
for i in list(range(0,5)):
    tempstat = pftgrouped.managed.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Managed Grass (% cover)', fontsize=25)
    axs[j,k].set_title('f)', loc='left', fontsize=28)
    
# trees
j,k = 1,2
axs[j,k].grid()
print('trees')
for i in list(range(0,5)):
    tempstat = pftgrouped.trees.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Trees (% cover)', fontsize=25)
    axs[j,k].set_title('g)', loc='left', fontsize=28)

# natural grass
j,k = 1,3
axs[j,k].grid()
print('nat grass')
for i in list(range(0,5)):
    tempstat = pftgrouped.grass.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Natural Grass (% cover)', fontsize=25)
    axs[j,k].set_title('h)', loc='left', fontsize=28)

plt.subplots_adjust(wspace=0.2, hspace=0.2)
plt.show()

#%%
#%%  Repeat for the 14 sub-pyromes

# Get Pyromes Data
pypath14 = 'path_to_file/14PyromesOrdered.nc'
pyromes14 = xr.open_dataset(pypath14).rename({'x':'lon', 'y':'lat'})
print(pyromes14)

pylabels = ['1a','1b','1c', '2a','2b', '3a','3b','3c','3d', '4a','4b','4c', '5a','5b']
cols = ['firebrick', 'firebrick', 'firebrick',  'orange', 'orange', 
        'yellow', 'yellow', 'yellow', 'yellow', 
        'dodgerblue','dodgerblue','dodgerblue', 'purple','purple']

quantls = [0.05, 0.25, 0.5, 0.75, 0.95]
pynumbers = [11,12,13, 21,22, 31,32,33,34, 41,42,43, 51,52]


fig, axs = plt.subplots(ncols=4, nrows=2, figsize=(40,20))
#plt.suptitle('Pyrome Land Cover', fontsize=30)
plt.setp(axs, xticks=[1,2,3,4,5,6,7,8,9,10,11,12,13,14], xticklabels=pylabels)

# Temperature MEan
j,k = 0,0
axs[j,k].grid()
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = tempmean.t2mmean.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('MAT ($\degree$C)', fontsize=25)
    axs[j,k].set_title('a)', loc='left', fontsize=28)

# Temperature Range
j,k = 0,1
axs[j,k].grid()
print('temp. range')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = temprange.t2m.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('$\Delta$ T ($\degree$C)', fontsize=25)
    axs[j,k].set_title('b)', loc='left', fontsize=28)

# Precipitation MEan
j,k = 0,2
axs[j,k].grid()
print('precipitation sum')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = precipsum.tpsum.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ.round(4))
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('MAP (mm)', fontsize=25)
    axs[j,k].set_title('c)', loc='left', fontsize=28)

# Precipitation Range
j,k = 0,3
axs[j,k].grid()
print('precipitation range')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = preciprange.tp.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ.round(4))
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('$\Delta$ P (mm)', fontsize=25)
    axs[j,k].set_title('d)', loc='left', fontsize=28)
    
# FWI MMM
j,k = 1,0
axs[j,k].grid()
print('fwi mmm')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = fwimmm.fwimmm.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('FWImax (-)', fontsize=25)
    axs[j,k].set_title('e)', loc='left', fontsize=28)
    
# managed grass
j,k = 1,1
axs[j,k].grid()
print('man grass')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = pftgrouped.managed.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Managed Grass (% cover)', fontsize=25)
    axs[j,k].set_title('f)', loc='left', fontsize=28)
    
# trees
j,k = 1,2
axs[j,k].grid()
print('trees')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = pftgrouped.trees.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Trees (% cover)', fontsize=25)
    axs[j,k].set_title('g)', loc='left', fontsize=28)

# natural grass
j,k = 1,3
axs[j,k].grid()
print('nat grass')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = pftgrouped.grass.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Natural Grass (% cover)', fontsize=25)
    axs[j,k].set_title('h)', loc='left', fontsize=28)

plt.subplots_adjust(wspace=0.2, hspace=0.2)
plt.show()


#%%
#%% Shrubs and Bare boxplots for 5 pyromes

pylabels = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
quantls = [0.05, 0.25, 0.5, 0.75, 0.95]

fig, axs = plt.subplots(ncols=2, nrows=1, figsize=(20,10), squeeze=False)
#plt.suptitle('Pyrome Land Cover', fontsize=30)
plt.setp(axs, xticks=[1,2,3,4,5], xticklabels=pylabels)

# Shrubs land cover
j,k = 0,0
axs[j,k].grid()
for i in list(range(0,5)):
    tempstat = pftgrouped.shrubs.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Shrubs (% cover)', fontsize=25)
    axs[j,k].set_title('a)', loc='left', fontsize=28)

# Bare land cover
j,k = 0,1
axs[j,k].grid()
print('temp. range')
for i in list(range(0,5)):
    tempstat = pftgrouped.bare.where(pyromes.refc==i+1)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', i+1)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Bare (% cover)', fontsize=25)
    axs[j,k].set_title('b)', loc='left', fontsize=28)
    
plt.subplots_adjust(wspace=0.2, hspace=0.2)
plt.show()

#%%  Repeat for the 14 sub-pyromes

# Get Pyromes Data
pypath14 = 'path_to_file/14PyromesOrdered.nc'
pyromes14 = xr.open_dataset(pypath14).rename({'x':'lon', 'y':'lat'})
print(pyromes14)

pylabels = ['1a','1b','1c', '2a','2b', '3a','3b','3c','3d', '4a','4b','4c', '5a','5b']
cols = ['firebrick', 'firebrick', 'firebrick',  'orange', 'orange', 
        'yellow', 'yellow', 'yellow', 'yellow', 
        'dodgerblue','dodgerblue','dodgerblue', 'purple','purple']

quantls = [0.05, 0.25, 0.5, 0.75, 0.95]
pynumbers = [11,12,13, 21,22, 31,32,33,34, 41,42,43, 51,52]


fig, axs = plt.subplots(ncols=2, nrows=1, figsize=(20,10), squeeze=False)
#plt.suptitle('Pyrome Land Cover', fontsize=30)
plt.setp(axs, xticks=[1,2,3,4,5,6,7,8,9,10,11,12,13,14], xticklabels=pylabels)

# Shrubs land cover
j,k = 0,0
axs[j,k].grid()
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = pftgrouped.shrubs.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Shrubs (% cover)', fontsize=25)
    axs[j,k].set_title('a)', loc='left', fontsize=28)

# Bare land cover
j,k = 0,1
axs[j,k].grid()
print('temp. range')
for i in list(range(0,14)):
    pyn = pynumbers[i]
    tempstat = pftgrouped.bare.where(pyromes14.refc==pyn)
    tempstatQ = tempstat.quantile(quantls)
    pftM = tempstat.mean().values
    print('.')
    print('pyrome', pyn)
    print(tempstatQ)
    axs[j,k].plot([i+1]*5, tempstatQ, color=cols[i])
    patchheight = tempstatQ.sel(quantile=0.75)-tempstatQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, tempstatQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[j,k].add_patch(box)
    axs[j,k].plot([i+0.77, i+1.25], [tempstatQ.sel(quantile=0.5)]*2, color='black')
    axs[j,k].plot(i+1, pftM, marker='.', markersize=18, color='black')
    axs[j,k].tick_params(axis='both', which='major', labelsize='20')
    axs[j,k].set_ylabel('Bare (% cover)', fontsize=25)
    axs[j,k].set_title('b)', loc='left', fontsize=28)

plt.subplots_adjust(wspace=0.2, hspace=0.2)
plt.show()
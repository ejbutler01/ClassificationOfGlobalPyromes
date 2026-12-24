#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Apr 21 10:47:08 2026

@author: ebutler
"""

import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
import matplotlib.patheffects as mpe
from scipy.ndimage import gaussian_filter1d
import time

pyromes5path = 'path_to_file/14PyromesAs5.nc'
pyromes5 = xr.open_dataset(pyromes5path)

pycharspath = 'path_to_file/4characteristics_PIXEL_FINAL2_AT.nc'
refdata = xr.open_dataset(pycharspath).drop('quantile')

#%%
pyref = pyromes5.refc
refdata2 = refdata.where(pyref>0)

#%% Plot all together

pylabels = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']

quantls = [0.05, 0.25, 0.5, 0.75, 0.95]

titlesize = 25
axislabelsize = 22
ticklabels = 20

fig, axs = plt.subplots(ncols=2, nrows=2, figsize=(20,15))
#plt.suptitle('Pyrome Characteristics', fontsize=30)
plt.setp(axs,   xticks=[1,2,3,4,5], xticklabels=pylabels)


print('.')
print('burned area')
# Burned Area
axs[0,0].grid()
for i in list(range(0,5)):
    appyrs = refdata2.burned_area.where(pyref==i+1)
    print('pyrome', i+1)
    appyrsQ = appyrs.quantile(quantls)*100
    print(appyrsQ.values)
    axs[0,0].plot([i+1]*5, appyrsQ, color=cols[i])
    patchheight = appyrsQ.sel(quantile=0.75)-appyrsQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, appyrsQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[0,0].add_patch(box)
    axs[0,0].plot([i+0.77, i+1.25], [appyrsQ.sel(quantile=0.5)]*2, color='black')

axs[0,0].tick_params(axis='both', which='major', labelsize=ticklabels)
axs[0,0].set_yscale('log')
axs[0,0].set_ylabel('BA (%)', fontsize=axislabelsize)
axs[0,0].set_title('a)', loc='left', fontsize=titlesize)

print('.')
print('fire size')
# Fire Size
axs[1,0].grid()
for i in list(range(0,5)):
    firssn = refdata2.fire_size.where(pyref==i+1)
    print('pyrome', i+1)
    firssnQ = firssn.quantile(quantls)
    print(firssnQ.values)
    axs[1,0].plot([i+1]*5, firssnQ, color=cols[i])
    patchheight = firssnQ.sel(quantile=0.75)-firssnQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, firssnQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[1,0].add_patch(box)
    axs[1,0].plot([i+0.77, i+1.25], [firssnQ.sel(quantile=0.5)]*2, color='black')

axs[1,0].tick_params(axis='both', which='major', labelsize=ticklabels)    
axs[1,0].set_yscale('log')
axs[1,0].set_ylabel('FS ($km^2$)', fontsize=axislabelsize)
axs[1,0].set_title('c)', loc='left', fontsize=titlesize)

print('.')
print('fire season')
# FireSeason
axs[0,1].grid()
for i in list(range(0,5)):
    prpbn = refdata2.fire_season.where(pyref==i+1)
    print('pyrome', i+1)
    prpbnQ = prpbn.quantile(quantls)
    print(prpbnQ.values)
    axs[0,1].plot([i+1]*5, prpbnQ, color=cols[i])
    patchheight = prpbnQ.sel(quantile=0.75)-prpbnQ.sel(quantile=0.25)
    ypatch = prpbnQ.sel(quantile=0.25)
    if patchheight<1:
        patchheight=0.1
        ypatch = prpbnQ.sel(quantile=0.25)-0.05
    if patchheight ==1:
        patchheight=1.05
        ypatch = prpbnQ.sel(quantile=0.25)-0.05
    box = mpl.patches.Rectangle((i+0.75, ypatch), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[0,1].add_patch(box)
    axs[0,1].plot([i+0.77, i+1.25], [prpbnQ.sel(quantile=0.5)]*2, color='black')

axs[0,1].tick_params(axis='both', which='major', labelsize=ticklabels)
axs[0,1].set_ylabel('FSL (months)', fontsize=axislabelsize)
axs[0,1].set_title('b)', loc='left', fontsize=titlesize)

print('.')
print('return time')
# Return Time
axs[1,1].grid()
for i in list(range(0,5)):
    mfisz = refdata2.return_time.where(pyref==i+1)
    print('pyrome', i+1)
    mfiszQ = mfisz.quantile(quantls)
    print(mfiszQ.values)
    axs[1,1].plot([i+1]*5, mfiszQ, color=cols[i])
    patchheight = mfiszQ.sel(quantile=0.75)-mfiszQ.sel(quantile=0.25)
    ypatch = mfiszQ.sel(quantile=0.25)
    if patchheight < 1:
        patchheight=0.7
        ypatch = mfiszQ.sel(quantile=0.25)-0.35
    box = mpl.patches.Rectangle((i+0.75, ypatch), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[1,1].add_patch(box)
    axs[1,1].plot([i+0.77, i+1.25], [mfiszQ.sel(quantile=0.5)]*2, color='black')

axs[1,1].tick_params(axis='both', which='major', labelsize=ticklabels)
#axs[1,1].set_yscale('log')
axs[1,1].set_ylabel('RT (years)', fontsize=axislabelsize)
axs[1,1].set_title('d)', loc='left', fontsize=titlesize)

plt.show()

#%% For the 14 pyromes

pyromes14path = 'path_to_file/14PyromesOrdered.nc'
pyromes14 = xr.open_dataset(pyromes14path).refc

pylabels = ['1a','1b','1c', '2a','2b', '3a','3b','3c','3d', '4a','4b','4c', '5a','5b']
cols = ['firebrick', 'firebrick', 'firebrick',  'orange', 'orange', 
        'yellow', 'yellow', 'yellow', 'yellow', 
        'dodgerblue','dodgerblue','dodgerblue', 'purple','purple']

quantls = [0.05, 0.25, 0.5, 0.75, 0.95]
pynumbers = [11,12,13, 21,22, 31,32,33,34, 41,42,43, 51,52]

#%% Plot the 14 pyromes

titlesize = 25
axislabelsize = 22
ticklabels = 20

fig, axs = plt.subplots(ncols=2, nrows=2, figsize=(20,15))
#plt.suptitle('Pyrome Characteristics', fontsize=30)
plt.setp(axs,   xticks=[1,2,3,4,5,6,7,8,9,10,11,12,13,14], xticklabels=pylabels)

# Burned Area
axs[0,0].grid()
for i in list(range(0,14)):
    appyrs = refdata2.burned_area.where(pyromes14==pynumbers[i])
    print(i)
    appyrsQ = appyrs.quantile(quantls)*100
    axs[0,0].plot([i+1]*5, appyrsQ, color=cols[i])
    patchheight = appyrsQ.sel(quantile=0.75)-appyrsQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, appyrsQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[0,0].add_patch(box)
    axs[0,0].plot([i+0.77, i+1.25], [appyrsQ.sel(quantile=0.5)]*2, color='black')

axs[0,0].tick_params(axis='both', which='major', labelsize=ticklabels)
axs[0,0].set_yscale('log')
axs[0,0].set_ylabel('BA (%)', fontsize=axislabelsize)
axs[0,0].set_title('a)', loc='left', fontsize=titlesize)

# Fire Size
axs[1,0].grid()
for i in list(range(0,14)):
    firssn = refdata2.fire_size.where(pyromes14==pynumbers[i])
    print(i)
    firssnQ = firssn.quantile(quantls)
    axs[1,0].plot([i+1]*5, firssnQ, color=cols[i])
    patchheight = firssnQ.sel(quantile=0.75)-firssnQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, firssnQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[1,0].add_patch(box)
    axs[1,0].plot([i+0.77, i+1.25], [firssnQ.sel(quantile=0.5)]*2, color='black')

axs[1,0].tick_params(axis='both', which='major', labelsize=ticklabels)    
axs[1,0].set_yscale('log')
axs[1,0].set_ylabel('FS ($km^2$)', fontsize=axislabelsize)
axs[1,0].set_title('c)', loc='left', fontsize=titlesize)

# FireSeason
axs[0,1].grid()
for i in list(range(0,14)):
    prpbn = refdata2.fire_season.where(pyromes14==pynumbers[i])
    print(i)
    prpbnQ = prpbn.quantile(quantls)
    axs[0,1].plot([i+1]*5, prpbnQ, color=cols[i])
    patchheight = prpbnQ.sel(quantile=0.75)-prpbnQ.sel(quantile=0.25)
    ypatch = prpbnQ.sel(quantile=0.25)
    if patchheight<1:
        patchheight=0.1
        ypatch = prpbnQ.sel(quantile=0.25)-0.05
    if patchheight ==1:
        patchheight=1.05
        ypatch = prpbnQ.sel(quantile=0.25)-0.05
    box = mpl.patches.Rectangle((i+0.75, ypatch), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[0,1].add_patch(box)
    axs[0,1].plot([i+0.77, i+1.25], [prpbnQ.sel(quantile=0.5)]*2, color='black')

axs[0,1].tick_params(axis='both', which='major', labelsize=ticklabels)
axs[0,1].set_ylabel('FSL (months)', fontsize=axislabelsize)
axs[0,1].set_title('b)', loc='left', fontsize=titlesize)

# Return Time
axs[1,1].grid()
for i in list(range(0,14)):
    mfisz = refdata2.return_time.where(pyromes14==pynumbers[i])
    print(i)
    mfiszQ = mfisz.quantile(quantls)
    axs[1,1].plot([i+1]*5, mfiszQ, color=cols[i])
    patchheight = mfiszQ.sel(quantile=0.75)-mfiszQ.sel(quantile=0.25)
    ypatch = mfiszQ.sel(quantile=0.25)
    if patchheight < 1:
        patchheight=0.7
        ypatch = mfiszQ.sel(quantile=0.25)-0.35
    box = mpl.patches.Rectangle((i+0.75, ypatch), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs[1,1].add_patch(box)
    axs[1,1].plot([i+0.77, i+1.25], [mfiszQ.sel(quantile=0.5)]*2, color='black')

axs[1,1].tick_params(axis='both', which='major', labelsize=ticklabels)
#axs[1,1].set_yscale('log')
axs[1,1].set_ylabel('RT (years)', fontsize=axislabelsize)
axs[1,1].set_title('d)', loc='left', fontsize=titlesize)

plt.show()

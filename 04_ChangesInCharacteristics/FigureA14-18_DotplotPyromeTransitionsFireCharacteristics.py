#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 19 11:30:54 2026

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
import pandas as pd

import pickle

# Get Pyromes Data
pyromespath = "path_to_file/14PyromesAs5_Periods_Final.nc"
pyromes = xr.open_dataset(pyromespath).rename({'x':'lon', 'y':'lat'})
print(pyromes)

transpath = "path_to_file/14PyromesAs5_Transitions_Final.nc"
trans = xr.open_dataset(transpath).rename({'x':'lon', 'y':'lat'})
print(trans)

transtable = pd.read_csv('path_to_file/TransitionsTable.csv', index_col='id')
print(transtable)

regionspath =  "path_to_file/GFED5.1_regional_mask_pixel.nc"
regions = xr.open_dataset(regionspath)
regionslist = ['BONA', 'TENA', 'CEAM', 'NHSA', 'SHSA', 'EURO', 'MIDE', 'NHAF', 'SHAF', 'BOAS', 'CEAS', 'SEAS', 'EQAS', 'AUST']

#%% Fire characteristics

firep1_path = "path_to_file/4characteristics_PIXEL_FINAL2_P1.nc"
firep3_path = "path_to_file/4characteristics_PIXEL_FINAL2_P3.nc"

firep1 = xr.open_dataset(firep1_path).rename({'x':'lon', 'y':'lat'}).drop('quantile')
firep3 = xr.open_dataset(firep3_path).rename({'x':'lon', 'y':'lat'}).drop('quantile')
print(firep1)
print(firep3)

firechange = (firep3 - firep1)
print(firechange)

firepercent = (firechange/firep1)*100
print(firepercent)

#%% Count every Type of transition & add to the transitions array

lister = np.arange(0,125,1)

for i in list(range(31,156)):
    count = trans.Type.where(trans.Type==i).count().values
    lister[i-31] = count

transtable['counts'] = lister.tolist()

print(transtable)

pylist = ['py1', 'py2', 'py3', 'py4', 'py5']

#%% Make a new dataset by transition

typecodes13 =  [31,56,61,81,91,106,121,131,151,  32,37,62,87,92,112,122,137,152,  33,34,63,68,93,118,123,143,153,  34,49,64,74,94,99,124,149,154,  35,55,65,80,95,105,125,130,155]
transcodes13 = [11,12,12,13,13, 14, 14, 15, 15,  21,21,22,23,23, 24, 24, 25, 25,  31,31,32,32,33, 34, 34, 35, 35,  41,41,42,42,43,43, 44, 45, 45,  51,51,52,52,53, 53, 54, 54, 55]

uniquelist = list(set(transcodes13))
countslist = []

# new datset by transition
for t in uniquelist:
    i = [j for j, e in enumerate(transcodes13) if e == t]                          
    typecode = [typecodes13[j] for j in i]
    print(typecode)
    transslice = trans.Type.where(trans.Type.isin(typecode) == True)
    counts = transslice.count().values
    countslist = countslist + [counts]
    newslice = transslice.expand_dims(dim={'typecode':[t]})
    if t ==11:
        trans_p1p3 = newslice
    else:
        trans_p1p3 = xr.merge([trans_p1p3, newslice])
        
#%% Transitions Per Region as 1 figure - Calculate as dictionary

firelist = firechange.keys()
regionslistn = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]

# initialise dictionries
outdict = {}
for x in ['value', 'percent', 'sum']:
    outdict[x] = {}
    for f in firelist:
        outdict[x][f] = {}
        for j in pylist:
            outdict[x][f][j] = pd.DataFrame(data=None, index=regionslist, columns=pylist).astype(float)

totaldict = {}
for j in pylist:
    totaldict[j] = pd.DataFrame(data=None, index=regionslist, columns=['total']).astype(float)
    
countsdict = {}
for j in pylist:
    countsdict[j] = pd.Series(data=None, index=pylist).astype(float)
    
components = {}
for j in pylist:
    components[j] = pd.DataFrame(data=None, index=regionslist, columns=pylist).astype(float)

# Fill dictionaries

t1 = time.time()

for f in firelist:
    
    firechar_change = firechange[f]
    firechar_percent = firepercent[f]
    
    for i in list(range(1,6)):
        
        countsslice = countslist[(i-1)*5:i*5]
        countsdict[pylist[i-1]] = pd.Series(countsslice, index=pylist).astype(float)
        
        segmentlist = list(set([x for x in transcodes13 if i*10 <= x <= (i+1)*10]))
        
        for r in regionslistn:
            reg = regionslist[r-1]
            
            mapslice = trans_p1p3.Type.where(regions.basis_regions==r)
            
            fireslicev = firechar_change.where(regions.basis_regions==r)
            fireslicep = firechar_percent.where(regions.basis_regions==r)
            
            regiontotal = 0
            for u in segmentlist:
                
                segment = mapslice.sel(typecode=u)
                fire_medv = fireslicev.where(segment>0).median().values
                fire_medp = fireslicep.where(segment>0).median().values
                fire_sum = fireslicev.where(segment>0).sum().values
                
                j = u-(i*10)-1
                
                outdict['value'][f][pylist[i-1]].loc[reg, pylist[j]] = fire_medv
                outdict['percent'][f][pylist[i-1]].loc[reg, pylist[j]] = fire_medp
                outdict['sum'][f][pylist[i-1]].loc[reg, pylist[j]] = fire_sum
                components[pylist[i-1]].loc[reg, pylist[j]] = segment.count().values
                
                regiontotal = regiontotal + segment.count().values
            totaldict[pylist[i-1]].loc[reg, 'total'] = regiontotal
                
        
        print('.')
        print(f)
        print('From Py{} Period 1 to ... Period 3'.format(i))
        print(outdict['percent'][f][pylist[i-1]])
        
t2 = time.time()
print('Time Taken:', round((t2-t1)/60, 2), 'minutes')

#%%
file = open('path_to_file/FireCharsInRegionsTransitionsForDotplotGFED.pkl', 'wb')
pickle.dump(outdict, file)
file.close()

#%% Open file later

with open('path_to_file/FireCharsInRegionsTransitionsForDotplotGFED.pkl', 'rb') as f:
    outdict = pickle.load(f)

#%% Plot the numbers for each transition type as scatter grid

fig, ax = plt.subplots(ncols=5, figsize=(18,10))
vmin,vmax = 0, 30000

ygrid = np.arange(-0.5,20.5,1)
xgrid = np.arange(-0.5,4.5,1)
xticks = xgrid+0.5
yticks = ygrid+0.5

mycmap = plt.cm.get_cmap('jet')
mycmap.set_bad('grey')

for i in list(range(1,6)):
    
    k = pylist[i-1]
    
    flattened = components[k].to_numpy().flatten()
    column1 = pylist*len(regionslist)
    column2 = []
    for j in list(range(0,len(regionslist))):
        column2 = column2 + [regionslist[j]]*len(pylist)
        
    scatterdata = pd.DataFrame(data={'region':column2, 'pyromeP3':column1, 'counts':flattened})

    print(scatterdata)
    
    img = ax[i-1].scatter(x=scatterdata.pyromeP3, y=scatterdata.region, s=scatterdata.counts.pow(0.7))
    ax[i-1].yaxis.set_inverted(True)
    ax[i-1].set_xticks(ticks=xticks, labels=pylist)

    ax[i-1].set_yticks(ticks=yticks, labels=regionslist)

    ax[i-1].set_yticks(ygrid, minor=True)
    ax[i-1].set_xticks(xgrid, minor=True)
    
    ax[i-1].grid(which='minor')
    
    ax[i-1].set_xlim([-0.5, 4.5])
    ax[i-1].set_ylim([20.5, -0.5])
    
    ax[i-1].set_title('Period 1 Py{}, Period 3 ... '.format(i))

plt.suptitle('Magnitude of Pixels in Each Transition (P1 and P3)')
fig.colorbar(img, ax=ax, pad=0.01)    
plt.show() 

#%% Plot the fire characteristics - 1 figure per characteristic - raw numbers (median)

firenamelist = ['Burned Area Proportion', 'Fire Season Length (months)', 'Return Time (years)', 'Max. Fire Size (sqkm)']
p = -1
boundslist = [[-0.2, 0.2], [-4.2, 4.2], [-62, 62], [-1000, 1000]]

for f in firelist:
    
    p = p+1
    fig, ax = plt.subplots(ncols=5, figsize=(20,10))
    vmin,vmax = boundslist[p][:]
    
    ygrid = np.arange(-0.5,20.5,1)
    xgrid = np.arange(-0.5,4.5,1)
    xticks = xgrid+0.5
    yticks = ygrid+0.5
    
    mycmap = plt.cm.get_cmap('coolwarm')
    mycmap.set_bad('grey')
    
    for i in list(range(1,6)):
        
        k = pylist[i-1]
        
        fireflattened = outdict['value'][f][k].to_numpy().flatten()
        flattened = components[k].to_numpy().flatten()
        column1 = pylist*len(regionslist)
        column2 = []
        for j in list(range(0,len(regionslist))):
            column2 = column2 + [regionslist[j]]*len(pylist)
            
        scatterdata = pd.DataFrame(data={'region':column2, 'pyromeP3':column1, 'counts':flattened, 'firefeature':fireflattened})

        print(scatterdata)
        
        img = ax[i-1].scatter(x=scatterdata.pyromeP3, y=scatterdata.region, s=scatterdata.counts.pow(0.7), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
        ax[i-1].set_xticks(ticks=xticks, labels=pylist)
    
        ax[i-1].set_yticks(ticks=yticks, labels=regionslist)
    
        ax[i-1].set_yticks(ygrid, minor=True)
        ax[i-1].set_xticks(xgrid, minor=True)
        ax[i-1].grid(which='minor')
        ax[i-1].set_title('Period 1 Py{}, Period 3 ... '.format(i))
        
        ax[i-1].set_xlim([-0.5, 4.5])
        ax[i-1].set_ylim([20.5, -0.5])
    
    plt.suptitle('Median Change in {} Between P1 and P3'.format(firenamelist[p]))
    fig.colorbar(img, ax=ax, pad=0.01)    
    plt.show() 
    
#%% Plot the fire characteristics - 1 figure per characteristic - percentages (median)

firenamelist = ['Burned Area Proportion', 'Fire Season Length (months)', 'Return Time (years)', 'Max. Fire Size (sqkm)']
p = -1
boundslist = [[-300, 300], [-300, 300], [-300, 300], [-300, 300]]

for f in firelist:
    
    p = p+1
    fig, ax = plt.subplots(ncols=5, figsize=(20,10))
    vmin,vmax = boundslist[p][:]
    
    ygrid = np.arange(-0.5,13.5,1)
    xgrid = np.arange(-0.5,4.5,1)
    xticks = xgrid+0.5
    yticks = ygrid+0.5
    
    mycmap = plt.cm.get_cmap('coolwarm')
    mycmap.set_bad('grey')
    
    for i in list(range(1,6)):
        
        k = pylist[i-1]
        
        fireflattened = outdict['percent'][f][k].to_numpy().flatten()
        flattened = components[k].to_numpy().flatten()
        column1 = pylist*len(regionslist)
        column2 = []
        for j in list(range(0,len(regionslist))):
            column2 = column2 + [regionslist[j]]*len(pylist)
            
        scatterdata = pd.DataFrame(data={'region':column2, 'pyromeP3':column1, 'counts':flattened, 'firefeature':fireflattened})

        print(scatterdata)
        
        img = ax[i-1].scatter(x=scatterdata.pyromeP3, y=scatterdata.region, s=scatterdata.counts.pow(0.7), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
        ax[i-1].set_xticks(ticks=xticks, labels=pylist)
    
        ax[i-1].set_yticks(ticks=yticks, labels=regionslist)
    
        ax[i-1].set_yticks(ygrid, minor=True)
        ax[i-1].set_xticks(xgrid, minor=True)
        ax[i-1].grid(which='minor')
        ax[i-1].set_title('Period 1 Py{}, Period 3 ... '.format(i))
        
        ax[i-1].set_xlim([-0.5, 4.5])
        ax[i-1].set_ylim([13.5, -0.5])
    
    plt.suptitle('Percentage Change in {} Between P1 and P3'.format(firenamelist[p]))
    fig.colorbar(img, ax=ax, pad=0.01)    
    plt.show() 
    
#%% Plot the fire characteristics - 1 figure per original pyrome - percentages (median)

firenamelist = ['BA', 'FSL', 'RT', 'FS']
panellabels = ['a)', 'b)', 'c)', 'd)']

boundslist = [[-300, 300], [-300, 300], [-300, 300], [-300, 300]]

mycmap = plt.cm.get_cmap('coolwarm')
mycmap.set_bad('grey')

tfs = 22 # ticks fontsize
pfs = 26 # panel labels fontsize
hfs = 24 # panel titles fontsize


for i in list(range(1,6)):
    
    p=-1
    
    k = pylist[i-1]
    
    #p = p+1
    fig, ax = plt.subplots(ncols=4, figsize=(32,12))
    #vmin,vmax = boundslist[p][:]
    
    ygrid = np.arange(-0.5,13.5,1)
    xgrid = np.arange(-0.5,4.5,1)
    xticks = xgrid+0.5
    yticks = ygrid+0.5
    
    for f in firelist:
        
        p = p+1
        vmin,vmax = boundslist[p][:]
        
        fireflattened = outdict['percent'][f][k].to_numpy().flatten()
        flattened = components[k].to_numpy().flatten()
        column1 = pylist*len(regionslist)
        column2 = []
        for j in list(range(0,len(regionslist))):
            column2 = column2 + [regionslist[j]]*len(pylist)
            
        scatterdata = pd.DataFrame(data={'region':column2, 'pyromeP3':column1, 'counts':flattened, 'firefeature':fireflattened})

        print(scatterdata)
        
        img = ax[p].scatter(x=scatterdata.pyromeP3, y=scatterdata.region, s=scatterdata.counts.pow(0.7), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
        ax[p].set_xticks(ticks=xticks, labels=pylist, fontsize=tfs)
    
        ax[p].set_yticks(ticks=yticks, labels=regionslist, fontsize=tfs)
    
        ax[p].set_yticks(ygrid, minor=True)
        ax[p].set_xticks(xgrid, minor=True)
        ax[p].grid(which='minor')
        ax[p].set_title(firenamelist[p], fontsize=hfs)
        ax[p].set_title(panellabels[p], fontsize=pfs, loc='left')
        
        ax[p].set_xlim([-0.5, 4.5])
        ax[p].set_ylim([13.5, -0.5])
        
    kw = dict(prop='sizes', num=7, color='lightgrey', fmt='{x:.0f}', func=lambda s: np.power(s, (10/7)))
    legend = fig.legend(*img.legend_elements(**kw), loc=[0.86, 0.25], title='Counts', fontsize=tfs, labelspacing=2, title_fontsize=hfs)
    
    #plt.suptitle('Percentage Change in {} Between P1 and P3'.format(firenamelist[p]))
    #fig.supxlabel('Pyrome in period 2007 - 2018', y=0.06, fontsize=22)
    cax = fig.add_axes([0.97, 0.1, 0.02, 0.8])
    cbar=fig.colorbar(img, cax=cax, pad=0.01)  
    cbar.ax.tick_params(labelsize=tfs)
    cbar.set_label('% Change', fontsize=pfs)
    plt.show() 

#%% Create new dictionary with swapped pyromes

firelist = firechange.keys()
regionslistn = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]

# initialise dictionries
outdict2 = {}

for f in firelist:
    outdict2[f] = {}
    for j in pylist:
        outdict2[f][j] = pd.DataFrame(data=None, index=regionslist, columns=pylist).astype(float)
            
for f in firelist:
    
    for j in pylist:
        
        for r in regionslist:
            
            for i in pylist:
            
                outdict2[f][i].loc[r, j] = outdict['percent'][f][j].loc[r,i]

#%% Plot the fire characteristics - 1 figure per destination pyrome - percentages (median)

firenamelist = ['BA', 'FSL', 'RT', 'FS']
panellabels = ['a)', 'b)', 'c)', 'd)']

boundslist = [[-300, 300], [-300, 300], [-300, 300], [-300, 300]]

mycmap = plt.cm.get_cmap('coolwarm')
mycmap.set_bad('grey')

tfs = 22 # ticks fontsize
pfs = 26 # panel labels fontsize
hfs = 24 # panel titles fontsize


for i in list(range(1,6)):
    
    p=-1
    
    k = pylist[i-1]
    
    #p = p+1
    fig, ax = plt.subplots(ncols=4, figsize=(32,12))
    #vmin,vmax = boundslist[p][:]
    
    ygrid = np.arange(-0.5,13.5,1)
    xgrid = np.arange(-0.5,4.5,1)
    xticks = xgrid+0.5
    yticks = ygrid+0.5
    
    for f in firelist:
        
        p = p+1
        vmin,vmax = boundslist[p][:]
        
        fireflattened = outdict2[f][k].to_numpy().flatten()
        flattened = components[k].to_numpy().flatten()
        column1 = pylist*len(regionslist)
        column2 = []
        for j in list(range(0,len(regionslist))):
            column2 = column2 + [regionslist[j]]*len(pylist)
            
        scatterdata = pd.DataFrame(data={'region':column2, 'pyromeP3':column1, 'counts':flattened, 'firefeature':fireflattened})

        print(scatterdata)
        
        img = ax[p].scatter(x=scatterdata.pyromeP3, y=scatterdata.region, s=scatterdata.counts.pow(0.7), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
        ax[p].set_xticks(ticks=xticks, labels=pylist, fontsize=tfs)
    
        ax[p].set_yticks(ticks=yticks, labels=regionslist, fontsize=tfs)
    
        ax[p].set_yticks(ygrid, minor=True)
        ax[p].set_xticks(xgrid, minor=True)
        ax[p].grid(which='minor')
        ax[p].set_title(firenamelist[p], fontsize=hfs)
        ax[p].set_title(panellabels[p], fontsize=pfs, loc='left')
        
        ax[p].set_xlim([-0.5, 4.5])
        ax[p].set_ylim([13.5, -0.5])
        
    kw = dict(prop='sizes', num=7, color='lightgrey', fmt='{x:.0f}', func=lambda s: np.power(s, (10/7)))
    legend = fig.legend(*img.legend_elements(**kw), loc=[0.86, 0.25], title='Counts', fontsize=tfs, labelspacing=2, title_fontsize=hfs)
    
    #plt.suptitle('Percentage Change in {} Between P1 and P3'.format(firenamelist[p]))
    #fig.supxlabel('Pyrome in period 2007 - 2018', y=0.06, fontsize=22)
    cax = fig.add_axes([0.97, 0.1, 0.02, 0.8])
    cbar=fig.colorbar(img, cax=cax, pad=0.01)  
    cbar.ax.tick_params(labelsize=tfs)
    cbar.set_label('% Change', fontsize=pfs)
    plt.show() 
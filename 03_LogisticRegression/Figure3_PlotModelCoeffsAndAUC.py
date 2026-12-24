#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Apr 21 16:22:53 2026

@author: ebutler
"""

import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
import pandas as pd
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib as mpl
import matplotlib.gridspec as gridspec

import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.metrics import roc_auc_score
import scipy.stats as sstats

import pickle

#%% Potentially useful data

#%% Import Factors data

factortestpath="path_to_file/ERA5_FactorsLogReg_Alltime2D.nc"
factortestdata=xr.open_dataset(factortestpath).mean('time')
print(factortestdata)

factorpath="path_to_file/FactorsLogReg_Alltime2D.nc"
factordata =xr.open_dataset(factorpath)
print(factordata)

fwidata = factordata.mean('time')

#%% Import Pyrome data

# Get Pyromes Data
pyromespath = "path_to_file/14PyromesAs5.nc"
pyromes = xr.open_dataset(pyromespath).rename({'x':'lon', 'y':'lat'})
print(pyromes)

#%% TEST VERSION: Import FWI data, drop extra cats and keep only regions with pyromes

fwidata1 = fwidata.where(pyromes.refc > 0)
fwidatapy = fwidata1.drop(['popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND'])
fwidatapy['SHRUBS'] = fwidata1['SHRUBS-BD'] + fwidata1['SHRUBS-BE'] + fwidata1['SHRUBS-ND'] + fwidata1['SHRUBS-NE']
fwidatapy['TREES'] = fwidata1['TREES-BD'] + fwidata1['TREES-BE'] + fwidata1['TREES-ND'] + fwidata1['TREES-NE']

#fwidatapy['TREES_BD'] = fwidata1['TREES-BD']
#fwidatapy['TREES_BE'] = fwidata1['TREES-BE']
#fwidatapy['TREES_ND'] = fwidata1['TREES-ND']
#fwidatapy['TREES_NE'] = fwidata1['TREES-NE']

#fwidatapy['SHRUBS_BD'] = fwidata1['SHRUBS-BD']
#fwidatapy['SHRUBS_BE'] = fwidata1['SHRUBS-BE']
#fwidatapy['SHRUBS_ND'] = fwidata1['SHRUBS-ND']
#fwidatapy['SHRUBS_NE'] = fwidata1['SHRUBS-NE']

fwidatapy['GRASS_MAN'] = fwidata1['GRASS-MAN']
fwidatapy['GRASS_NAT'] = fwidata1['GRASS-NAT']

fwidatapy = fwidatapy.drop(['SNOWICE','TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','GRASS-MAN','GRASS-NAT'])
fwidatapy = fwidatapy.drop(['t2mmean', 't2mmax', 'fwimean', 'fwimax', 'popd', 'BARE', 'BUILT', 'tpsum'])

#%% use GFED 5.1 regions

#%% #########################################

regionspath =  "path_to_file/GFED5.1_regional_mask_pixel.nc"
regions = xr.open_dataset(regionspath)

#%% Load in data

with open('path_to_file/RegionsBootstrapFewVariables_01threshP_GFED.pkl', 'rb') as f:
    dat = pickle.load(f)
    
pydefs = ['py1', 'py2', 'py3', 'py4', 'py5']
keyslist = list(fwidatapy.keys())
regionslist = ['BONA', 'TENA', 'CEAM', 'NHSA', 'SHSA', 'EURO', 'MIDE', 'NHAF', 'SHAF', 'BOAS', 'CEAS', 'SEAS', 'EQAS', 'AUST']


#%% Plot

aucdata = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
for r in regionslist:
    aucdata.loc[r] = dat[r].loc[:,'AUC']

over85 = aucdata.where(aucdata>0.85)
nx,ny = over85.shape
Y,X,values = zip(*[(a,b,over85.iloc[a,b]) for a in range(nx) for b in range(ny)])
over75 = aucdata.where(aucdata>0.75)
nx2,ny2 = over75.shape
Y2,X2,values2 = zip(*[(a,b,over75.iloc[a,b]) for a in range(nx2) for b in range(ny2)])

#plotslist = ['AUC'] + keyslist
plotslist = ['AUC', 'fwimmm', 'GRASS_NAT', 'TREES', 'GRASS_MAN', 'SHRUBS', 'gdp']
nicelabels = ['AUC', 'FWImax', 'Natural Grass', 'Trees', ' Managed Grass', 'Shrubs', 'GDP']
abcd = ['a)', 'b)', 'c)', 'd)', 'e)', 'f)', 'g)']
emptyregions = ['','','','','','','','','','','','','','']
tfs = 19 # title font size
afs = 18 # ax tick labs font size
lfs = 25 # abcd label font size
cfs = 20 # colourbar fontsize


#fig, ax = plt.subplots(ncols=7, figsize=(45,10))
fig, ax = plt.subplots(ncols=7, figsize=(39,10))
i=-1

ygrid = np.arange(-0.5,13.5,1)
xgrid = np.arange(-0.5,4.5,1)
xticks = xgrid+0.5
yticks = ygrid+0.5

for v in plotslist:
    if v == 'AUC':
        i = i+1
        mycmap1 = plt.cm.get_cmap('jet')
        mycmap1.set_bad('grey')
        datatest = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
        for r in regionslist:
            datatest.loc[r] = dat[r].loc[:,'AUC']
        
        print(datatest)
        
        img1 = ax[i].matshow(datatest, cmap=mycmap1, vmin=0.5, vmax=1)
        ax[i].scatter(X2,Y2,s=45, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75, edgecolors='white')
        ax[i].scatter(X,Y,s=120, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75, edgecolors='black')
        
        ax[i].set_xticks(ticks=[0,1,2,3,4], labels=pydefs, fontsize=afs)
        ax[i].xaxis.tick_bottom()
        ax[i].set_yticks(ticks=yticks, labels=regionslist, fontsize=afs)
        ax[i].set_yticks(ygrid, minor=True)
        ax[i].set_xticks(xgrid, minor=True)
        ax[i].grid(which='minor')
        ax[i].set_title(nicelabels[i], fontsize=tfs)
        ax[i].set_title(abcd[i], fontsize=lfs, loc='left')
    
    else:
        mycmap = plt.cm.get_cmap('seismic')
        mycmap.set_bad('grey')
        i = i+1
        datatest = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
        for r in regionslist:
            row = dat[r][v]
            datatest.loc[r] = row.T
        
        print(datatest)
        
        img = ax[i].matshow(datatest, cmap=mycmap, vmin=-3, vmax=3)
        ax[i].scatter(X2,Y2,s=45, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75, edgecolors='white')
        ax[i].scatter(X,Y,s=120, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75, edgecolors='black')
        
        ax[i].set_xticks(ticks=[0,1,2,3,4], labels=pydefs, fontsize=afs)
        ax[i].xaxis.tick_bottom()
        #ax[i].set_yticks(ticks=yticks, labels=regionslist, fontsize=afs)
        ax[i].set_yticks(ticks=yticks, labels=emptyregions, fontsize=afs)
        ax[i].set_yticks(ygrid, minor=True)
        ax[i].set_xticks(xgrid, minor=True)
        ax[i].grid(which='minor')
        ax[i].set_title(nicelabels[i], fontsize=tfs)
        ax[i].set_title(abcd[i], fontsize=lfs, loc='left')

plt.subplots_adjust(wspace=-0.6, hspace=0.2)        
fig.colorbar(img1, ax=ax, pad=-0.1, location='left').ax.tick_params(labelsize=cfs)      
fig.colorbar(img, ax=ax, pad=0.01, location='right').ax.tick_params(labelsize=cfs)
#plt.suptitle('Coefficient Values')
plt.show()

#%% A different way of plotting


aucdata = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
for r in regionslist:
    aucdata.loc[r] = dat[r].loc[:,'AUC']

over85 = aucdata.where(aucdata>0.85)
nx,ny = over85.shape
Y,X,values = zip(*[(a,b,over85.iloc[a,b]) for a in range(nx) for b in range(ny)])
over75 = aucdata.where(aucdata>0.75)
nx2,ny2 = over75.shape
Y2,X2,values2 = zip(*[(a,b,over75.iloc[a,b]) for a in range(nx2) for b in range(ny2)])

tfs = 22 # title font size
afs = 20 # ax tick labs font size
lfs = 28 # abcd label font size
cfs = 20 # colourbar ticks fontsize
ctfs = 24 # colourbar title font size

plotslist = ['AUC', 'fwimmm', 'gdp', 'GRASS_NAT', 'TREES', 'GRASS_MAN', 'SHRUBS']
nicelabels = ['AUC', 'FWImax', 'GDP', 'Natural Grass', 'Trees', ' Managed Grass', 'Shrubs']
abcd = ['a)', 'b)', 'c)', 'd)', 'e)', 'f)', 'g)']

ygrid = np.arange(-0.5,13.5,1)
xgrid = np.arange(-0.5,4.5,1)
xticks = xgrid+0.5
yticks = ygrid+0.5

fig = plt.figure(figsize=(22,25))
gs = gridspec.GridSpec(2,8)

for i in range(0,7):
    if i < 3:
        axs = plt.subplot(gs[0, 2*i+2 : 2*i+4])
    else:
        axs = plt.subplot(gs[1, 2*i-6 : 2*i-4])
        
    v = plotslist[i]
    if v == 'AUC':
        mycmap1 = plt.cm.get_cmap('jet')
        mycmap1.set_bad('grey')
        datatest = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
        for r in regionslist:
            datatest.loc[r] = dat[r].loc[:,'AUC']
        
        print(datatest)
        
        img1 = axs.matshow(datatest, cmap=mycmap1, vmin=0.5, vmax=1)
        axs.scatter(X2,Y2,s=80, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75, edgecolors='white')
        axs.scatter(X,Y,s=230, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75, edgecolors='black')
        
        axs.set_xticks(ticks=[0,1,2,3,4], labels=pydefs, fontsize=afs)
        axs.xaxis.tick_bottom()
        axs.set_yticks(ticks=yticks, labels=regionslist, fontsize=afs)
        axs.set_yticks(ygrid, minor=True)
        axs.set_xticks(xgrid, minor=True)
        axs.grid(which='minor')
        axs.set_title(nicelabels[i], fontsize=tfs)
        axs.set_title(abcd[i], fontsize=lfs, loc='left')
        
    else:
        mycmap = plt.cm.get_cmap('seismic')
        mycmap.set_bad('grey')
        datatest = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
        for r in regionslist:
            row = dat[r][v]
            datatest.loc[r] = row.T
        
        print(datatest)
        
        img = axs.matshow(datatest, cmap=mycmap, vmin=-3, vmax=3)
        axs.scatter(X2,Y2,s=80, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75, edgecolors='white')
        axs.scatter(X,Y,s=230, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75, edgecolors='black')
        
        axs.set_xticks(ticks=[0,1,2,3,4], labels=pydefs, fontsize=afs)
        axs.xaxis.tick_bottom()
        axs.set_yticks(ticks=yticks, labels=regionslist, fontsize=afs)
        #axs.set_yticks(ticks=yticks, labels=emptyregions, fontsize=afs)
        axs.set_yticks(ygrid, minor=True)
        axs.set_xticks(xgrid, minor=True)
        axs.grid(which='minor')
        axs.set_title(nicelabels[i], fontsize=tfs)
        axs.set_title(abcd[i], fontsize=lfs, loc='left')

#fig.tight_layout()
fig.subplots_adjust(wspace=0.1, hspace=0.15) 

cax1 = fig.add_axes([0.26, 0.52, 0.02, 0.35])
cax2 = fig.add_axes([0.16, 0.52, 0.02, 0.35])

# auc cbar
cbar1 = fig.colorbar(img1, cax=cax1, location='left')
cbar1.ax.tick_params(labelsize=cfs)      
cbar1.set_label('AUC', fontsize=ctfs)
# coeffs cbar
cbar2 = fig.colorbar(img, cax=cax2, location='left')
cbar2.ax.tick_params(labelsize=cfs)      
cbar2.set_label('Coefficent value', fontsize=ctfs)
plt.show()

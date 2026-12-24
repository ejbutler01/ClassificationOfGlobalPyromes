#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr  1 12:30:41 2026

@author: ebutler
"""

import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.gridspec as gridspec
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

firep1_path = "path_to_file/FactorsLogReg_Alltime2D_Period1.nc"
firep3_path = "path_to_file/FactorsLogReg_Alltime2D_Period3.nc"

firep1 = xr.open_dataset(firep1_path).drop_dims('bnds').drop('time')
firep3 = xr.open_dataset(firep3_path).drop_dims('bnds').drop('time')
print(firep1)
print(firep3)

firep1['TREES'] = firep1['TREES-BD'] + firep1['TREES-BE'] + firep1['TREES-ND'] + firep1['TREES-NE']
firep1['SHRUBS'] = firep1['SHRUBS-BD'] + firep1['SHRUBS-BE'] + firep1['SHRUBS-ND'] + firep1['SHRUBS-NE']
firep3['TREES'] = firep3['TREES-BD'] + firep3['TREES-BE'] + firep3['TREES-ND'] + firep3['TREES-NE']
firep3['SHRUBS'] = firep3['SHRUBS-BD'] + firep3['SHRUBS-BE'] + firep3['SHRUBS-ND'] + firep3['SHRUBS-NE']


firep1 = firep1.drop(['SNOWICE','BARE', 'BUILT', 'TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','popd', 'popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND', 'fwimean', 'fwimax'])
firep3 = firep3.drop(['SNOWICE','BARE', 'BUILT', 'TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','popd', 'popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND', 'fwimean', 'fwimax'])

pft = firep3 - firep1

#pft1 = pft.drop(['BARE', 'BUILT', 'TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','popd', 'popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND', 'fwimean', 'fwimax'])

#pft_temp = xr.where(pft==0, np.nan, pft)
firep1_temp = xr.where(firep1==0, np.nan, firep1)
#firepercenttemp = (pft/firep1)*100
firepercenttemp = (pft/firep1_temp)*100
firepercent = xr.where(firepercenttemp==np.inf, np.nan, firepercenttemp)

firechange = (firep3 - firep1)
print(firechange)

#%% Transition as dictionary

firelist = firechange.keys()
regionslistn = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]

outdict = {}
for x in ['value', 'percent', 'components']:
    outdict[x] = pd.DataFrame(data=None, index=regionslist, columns=firelist).astype(float)
    
# Fill dictionaries

t1 = time.time()

for f in firelist:
    
    firechar_change = firechange[f].where(pyromes.refc>0)
    firechar_percent = firepercent[f].where(pyromes.refc>0)
        
    for r in regionslistn:
        reg = regionslist[r-1]
        
        fireslicev = firechar_change.where(regions.basis_regions==r)
        fireslicep = firechar_percent.where(regions.basis_regions==r)
        
        regiontotal = 0
        
        if f in ['gdp', 't2mmean', 't2mmax', 'tpsum', 'fwimmm']:
            fire_medv = fireslicev.median().values
            fire_medp = fireslicep.median().values
        else:
            fire_medv = fireslicev.mean().values
            fire_medp = fireslicep.mean().values

        outdict['value'].loc[reg, f] = fire_medv
        outdict['percent'].loc[reg, f] = fire_medp   

        outdict['components'].loc[reg, f] = fireslicev.count().values        
    
    print('.')
    print(f)
    print('Period 1 to ... Period 3')
    print(outdict['percent'])
        
t2 = time.time()
print('Time Taken:', round((t2-t1)/60, 2), 'minutes')

totalcomponents = outdict['components'].max(axis=1)

#%% Plot on dotplot

#%% Plot the non-fire characteristics - variable - 1 figure per original pyrome - percentages (median)

varnamelist1 = ['GDP']
varnamelist2 = ['Total Precip.', 'Mean Temp.', 'Max. Temp.', 'Peak Mnth FWI']
varnamelist3 = ['Man. Grass', 'Nat. Grass', 'Trees', 'Shrubs']
varlist1 = ['gdp']
varlist2 = ['tpsum', 't2mmean', 't2mmax', 'fwimmm']
varlist3 = ['GRASS-MAN', 'GRASS-NAT', 'TREES', 'SHRUBS']

boundslist1 = [[-200, 200]]
boundslist2 = [[-40, 40], [-40, 40], [-40, 40], [-40, 40]]
boundslist3 = [[-4, 4], [-4, 4], [-4, 4], [-4, 4]]

mycmap = plt.cm.get_cmap('coolwarm')
mycmap.set_bad('grey')
    
p=0

varlist = varlist2
varnamelist = varnamelist2
boundslist = boundslist2
plottitle = 'Land Cover'

size = len(varlist)

#p = p+1
fig, ax = plt.subplots(ncols=1, nrows=1, figsize=(((2*size)+1),12), squeeze=False)
#vmin,vmax = boundslist[p][:]

ygrid = np.arange(-0.5,13.5,1)
xgrid = np.arange(-0.5,size-0.5,1)
xticks = xgrid+0.5
yticks = ygrid+0.5
    

vmin,vmax = boundslist[p][:]
    
fireflattened = outdict['percent'][varlist].to_numpy().flatten()
flattened = outdict['components'][varlist].to_numpy().flatten()
column1 = varlist*len(regionslist)
column2 = []
for j in list(range(0,len(regionslist))):
   column2 = column2 + [regionslist[j]]*len(varlist)
        
scatterdata = pd.DataFrame(data={'region':column2, 'Variable':column1, 'counts':flattened, 'firefeature':fireflattened})

print(scatterdata)

img = ax[0,p].scatter(x=scatterdata.Variable, y=scatterdata.region, s=scatterdata.counts.pow(0.6), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
ax[0,p].set_xticks(ticks=xticks, labels=varnamelist, fontsize=15)

ax[0,p].set_yticks(ticks=yticks, labels=regionslist, fontsize=15)

ax[0,p].set_yticks(ygrid, minor=True)
ax[0,p].set_xticks(xgrid, minor=True)
ax[0,p].grid(which='minor')
#ax[0,p].set_title(plottitle, fontsize=22)

ax[0,p].set_xlim([-0.5, size-0.5])
ax[0,p].set_ylim([13.5, -0.5])

#plt.suptitle('Percentage Change in {} Between P1 and P3'.format(firenamelist[p]))
#fig.supxlabel('Pyrome in period 2007 - 2018', y=0.06, fontsize=22)
cbar=fig.colorbar(img, ax=ax, pad=0.01)  
cbar.ax.tick_params(labelsize=15)
plt.show()

#%%

#%% Plot altogether as one figure

mycmap = plt.cm.get_cmap('coolwarm')
mycmap.set_bad('grey')

tfs = 22 # ticks font size
lfs = 28 # abcd label font size
cfs = 26 # colourbar fontsize

ygrid = np.arange(-0.5,13.5,1)
yticks = ygrid+0.5

fig = plt.figure(figsize=(35, 13))
#gs = gridspec.GridSpec(1,9)
gs = gridspec.GridSpec(1,15)


# Plot A: climate 
#axs = plt.subplot(gs[0, 0: 2])
axs = plt.subplot(gs[0, 3: 4])

varnamelista = ['FWImax'] #['MAP', 'MAT', 'Tmax', 'FWImax']
varlista = ['fwimmm'] # ['tpsum', 't2mmean', 't2mmax', 'fwimmm']
boundslista = [[-40,40]] #[[-40, 40], [-40, 40], [-40, 40], [-40, 40]]
size = len(varlista)
xgrid = np.arange(-0.5,size-0.5,1)
xticks = xgrid+0.5
vmin,vmax = boundslista[0][:]

fireflattened = outdict['percent'][varlista].to_numpy().flatten()
flattened = outdict['components'][varlista].to_numpy().flatten()
column1 = varlista*len(regionslist)
column2 = []
for j in list(range(0,len(regionslist))):
   column2 = column2 + [regionslist[j]]*len(varlista)
        
scatterdata = pd.DataFrame(data={'region':column2, 'Variable':column1, 'counts':flattened, 'firefeature':fireflattened})
print(scatterdata)

imga = axs.scatter(x=scatterdata.Variable, y=scatterdata.region, s=scatterdata.counts.pow(0.6), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
axs.set_xticks(ticks=xticks, labels=varnamelista, fontsize=tfs)

axs.set_yticks(ticks=yticks, labels=regionslist, fontsize=tfs)
axs.set_yticks(ygrid, minor=True)
axs.set_xticks(xgrid, minor=True)
axs.grid(which='minor')
axs.set_title('a)', loc='left', fontsize=lfs)

axs.set_xlim([-0.5, size-0.5])
axs.set_ylim([13.5, -0.5])


# Plot B: Vegetation
#axs = plt.subplot(gs[0, 3: 5])
axs = plt.subplot(gs[0, 6: 10])

varnamelistb = ['Man. Grass', 'Trees', 'Nat. Grass', 'Shrubs']
varlistb = ['GRASS-MAN', 'TREES', 'GRASS-NAT', 'SHRUBS']
boundslistb = [[-4, 4], [-4, 4], [-4, 4], [-4, 4]]
size = len(varlistb)
xgrid = np.arange(-0.5,size-0.5,1)
xticks = xgrid+0.5
vmin,vmax = boundslistb[0][:]

fireflattened = outdict['value'][varlistb].to_numpy().flatten()
flattened = outdict['components'][varlistb].to_numpy().flatten()
column1 = varlistb*len(regionslist)
column2 = []
for j in list(range(0,len(regionslist))):
   column2 = column2 + [regionslist[j]]*len(varlistb)
        
scatterdata = pd.DataFrame(data={'region':column2, 'Variable':column1, 'counts':flattened, 'firefeature':fireflattened})
print(scatterdata)

imgb = axs.scatter(x=scatterdata.Variable, y=scatterdata.region, s=scatterdata.counts.pow(0.6), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
axs.set_xticks(ticks=xticks, labels=varnamelistb, fontsize=tfs)

axs.set_yticks(ticks=yticks, labels=regionslist, fontsize=tfs)
axs.set_yticks(ygrid, minor=True)
axs.set_xticks(xgrid, minor=True)
axs.grid(which='minor')
axs.set_title('b)', loc='left', fontsize=lfs)

axs.set_xlim([-0.5, size-0.5])
axs.set_ylim([13.5, -0.5])


# Plot C: GDP
#axs = plt.subplot(gs[0, 6: 7])
axs = plt.subplot(gs[0, 12: 13])

varnamelistc = ['GDP']
varlistc = ['gdp']
boundslistc = [[-200, 200]]
size = len(varlistc)
xgrid = np.arange(-0.5,size-0.5,1)
xticks = xgrid+0.5
vmin,vmax = boundslistc[0][:]

fireflattened = outdict['percent'][varlistc].to_numpy().flatten()
flattened = outdict['components'][varlistc].to_numpy().flatten()
column1 = varlistc*len(regionslist)
column2 = []
for j in list(range(0,len(regionslist))):
   column2 = column2 + [regionslist[j]]*len(varlistc)
        
scatterdata = pd.DataFrame(data={'region':column2, 'Variable':column1, 'counts':flattened, 'firefeature':fireflattened})
print(scatterdata)

imgc = axs.scatter(x=scatterdata.Variable, y=scatterdata.region, s=scatterdata.counts.pow(0.6), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
axs.set_xticks(ticks=xticks, labels=varnamelistc, fontsize=tfs)

axs.set_yticks(ticks=yticks, labels=regionslist, fontsize=tfs)
axs.set_yticks(ygrid, minor=True)
axs.set_xticks(xgrid, minor=True)
axs.grid(which='minor')
axs.set_title('c)', loc='left', fontsize=lfs)

axs.set_xlim([-0.5, size-0.5])
axs.set_ylim([13.5, -0.5])


# Add colourbars and legend
caxa = fig.add_axes([0.335, 0.15, 0.02, 0.7])
cbara=fig.colorbar(imga, cax=caxa, pad=0.01)  
cbara.ax.tick_params(labelsize=tfs)
cbara.set_label('% Change', fontsize=cfs)

caxb = fig.add_axes([0.65, 0.15, 0.02, 0.7])
cbarb=fig.colorbar(imgb, cax=caxb, pad=0.01)  
cbarb.ax.tick_params(labelsize=tfs)
cbarb.set_label('Change in % cover', fontsize=cfs)

caxc = fig.add_axes([0.807, 0.15, 0.02, 0.7])
cbarc=fig.colorbar(imgc, cax=caxc, pad=0.01)  
cbarc.ax.tick_params(labelsize=tfs)
cbarc.set_label('% Change', fontsize=cfs)

kw = dict(prop='sizes', num=6, color='lightgrey', fmt='{x:.0f}', func=lambda s: np.power(s, (10/6)))
legend = fig.legend(*imgb.legend_elements(**kw), loc=[0.895, 0.25], title='Counts', fontsize=tfs, labelspacing=2, title_fontsize=cfs)

#fig.tight_layout()
plt.show()

#%% Plot just the climate factors for supplement

mycmap = plt.cm.get_cmap('coolwarm')
mycmap.set_bad('grey')

tfs = 22 # ticks font size
lfs = 28 # abcd label font size
cfs = 26 # colourbar fontsize

ygrid = np.arange(-0.5,13.5,1)
yticks = ygrid+0.5

fig = plt.figure(figsize=(15, 13))
#gs = gridspec.GridSpec(1,9)
gs = gridspec.GridSpec(1,6)


# Plot A: climate 
#axs = plt.subplot(gs[0, 0: 2])
axs = plt.subplot(gs[0, 0: 4])

varnamelista = ['MAP', 'MAT', 'Tmax', 'FWImax']
varlista = ['tpsum', 't2mmean', 't2mmax', 'fwimmm']
boundslista = [[-40, 40], [-40, 40], [-40, 40], [-40, 40]]
size = len(varlista)
xgrid = np.arange(-0.5,size-0.5,1)
xticks = xgrid+0.5
vmin,vmax = boundslista[0][:]

fireflattened = outdict['percent'][varlista].to_numpy().flatten()
flattened = outdict['components'][varlista].to_numpy().flatten()
column1 = varlista*len(regionslist)
column2 = []
for j in list(range(0,len(regionslist))):
   column2 = column2 + [regionslist[j]]*len(varlista)
        
scatterdata = pd.DataFrame(data={'region':column2, 'Variable':column1, 'counts':flattened, 'firefeature':fireflattened})
print(scatterdata)

imga = axs.scatter(x=scatterdata.Variable, y=scatterdata.region, s=scatterdata.counts.pow(0.6), c=scatterdata.firefeature, vmin=vmin, vmax=vmax, cmap=mycmap)
axs.set_xticks(ticks=xticks, labels=varnamelista, fontsize=tfs)

axs.set_yticks(ticks=yticks, labels=regionslist, fontsize=tfs)
axs.set_yticks(ygrid, minor=True)
axs.set_xticks(xgrid, minor=True)
axs.grid(which='minor')
#axs.set_title('a)', loc='left', fontsize=lfs)

axs.set_xlim([-0.5, size-0.5])
axs.set_ylim([13.5, -0.5])

# Add colourbars and legend
caxa = fig.add_axes([0.67, 0.15, 0.06, 0.7])
cbara=fig.colorbar(imga, cax=caxa, pad=0.01)  
cbara.ax.tick_params(labelsize=tfs)
cbara.set_label('% Change', fontsize=cfs)

kw = dict(prop='sizes', num=6, color='lightgrey', fmt='{x:.0f}', func=lambda s: np.power(s, (10/6)))
legend = fig.legend(*imgb.legend_elements(**kw), loc=[0.83, 0.25], title='Counts', fontsize=tfs, labelspacing=2, title_fontsize=cfs)

#fig.tight_layout()
plt.show()





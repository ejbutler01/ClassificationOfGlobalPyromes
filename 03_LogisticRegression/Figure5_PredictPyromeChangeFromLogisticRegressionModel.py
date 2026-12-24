#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar 20 12:18:50 2026

@author: ebutler
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 11:39:24 2025

@author: ebutler
"""


import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
import pandas as pd
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib as mpl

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
pyromespath = "path_to_file/14PyromesAs5_Periods_Final.nc"
pyromes = xr.open_dataset(pyromespath).rename({'x':'lon', 'y':'lat'})
print(pyromes)

#%% TEST VERSION: Import FWI data, drop extra cats and keep only regions with pyromes

fwidata1 = fwidata.where(pyromes.refc > 0)
fwidatapy = fwidata1.drop(['popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND'])
fwidatapy['SHRUBS'] = fwidata1['SHRUBS-BD'] + fwidata1['SHRUBS-BE'] + fwidata1['SHRUBS-ND'] + fwidata1['SHRUBS-NE']
fwidatapy['TREES'] = fwidata1['TREES-BD'] + fwidata1['TREES-BE'] + fwidata1['TREES-ND'] + fwidata1['TREES-NE']

fwidatapy['GRASS_MAN'] = fwidata1['GRASS-MAN']
fwidatapy['GRASS_NAT'] = fwidata1['GRASS-NAT']

fwidatapy = fwidatapy.drop(['SNOWICE','TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','GRASS-MAN','GRASS-NAT'])
fwidatapy = fwidatapy.drop(['t2mmean', 't2mmax', 'fwimean', 'fwimax', 'popd', 'BARE', 'BUILT', 'tpsum'])

#%% use GFED regions mask

regionspath =  "path_to_file/GFED5.1_regional_mask_pixel.nc"
regions = xr.open_dataset(regionspath)

#%% #########################################

#%% Load in data

with open('path_to_file/RegionsBootstrapFewVariables_01threshP_GFED.pkl', 'rb') as f:
    dat = pickle.load(f)
    
pydefs = ['py1', 'py2', 'py3', 'py4', 'py5']
keyslist = list(fwidatapy.keys())
regionslist = ['BONA', 'TENA', 'CEAM', 'NHSA', 'SHSA', 'EURO', 'MIDE', 'NHAF', 'SHAF', 'BOAS', 'CEAS', 'SEAS', 'EQAS', 'AUST']

for r in regionslist:
    print(r)
    print(dat[r].drop('LRmodel', axis=1))
    print(':')

#%% Test first data - AUC

datatest = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
for r in regionslist:
    datatest.loc[r] = dat[r].loc[:,'AUC']

ygrid = np.arange(-0.5,13.5,1)
xgrid = np.arange(-0.5,4.5,1)
xticks = xgrid+0.5
yticks = ygrid+0.5

print(datatest)
print(datatest.mean(axis=1)) #.sort_values(axis=0, ascending=False))
print(datatest.mean())
print(datatest.mean().mean(axis=0))

mycmap = plt.cm.get_cmap('jet')
mycmap.set_bad('grey')

over85 = datatest.where(datatest>0.85)
nx,ny = over85.shape
Y,X,values = zip(*[(a,b,over85.iloc[a,b]) for a in range(nx) for b in range(ny)])
over75 = datatest.where(datatest>0.75)
nx2,ny2 = over75.shape
Y2,X2,values2 = zip(*[(a,b,over75.iloc[a,b]) for a in range(nx2) for b in range(ny2)])

fig, ax = plt.subplots(figsize=(32,8))
img = ax.matshow(datatest, cmap=mycmap, vmin=0.5, vmax=1)
ax.scatter(X2,Y2,s=30, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75)
ax.scatter(X,Y,s=80, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75)
ax.set_xticks(ticks=[0,1,2,3,4], labels=pydefs)
ax.set_yticks(ticks=yticks, labels=regionslist)
ax.set_yticks(ygrid, minor=True)
ax.set_xticks(xgrid, minor=True)
ax.grid(which='minor')
fig.colorbar(img, ax=ax, pad=0.01)
plt.title('AUC of best models (no threshold)')
plt.show()

#%% colourplot for each variable with dots and stars

aucdata = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
for r in regionslist:
    aucdata.loc[r] = dat[r].loc[:,'AUC']

over85 = aucdata.where(aucdata>0.85)
nx,ny = over85.shape
Y,X,values = zip(*[(a,b,over85.iloc[a,b]) for a in range(nx) for b in range(ny)])
over75 = aucdata.where(aucdata>0.75)
nx2,ny2 = over75.shape
Y2,X2,values2 = zip(*[(a,b,over75.iloc[a,b]) for a in range(nx2) for b in range(ny2)])

mycmap = plt.cm.get_cmap('seismic')
mycmap.set_bad('grey')

fig, ax = plt.subplots(ncols=6, figsize=(22,10))
i=-1

xgrid = np.arange(-0.5,4.5,1)
xticks = xgrid+0.5

for v in keyslist:
    i = i+1
    datatest = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
    for r in regionslist:
        row = dat[r][v]
        datatest.loc[r] = row.T
    
    print(datatest)
    
    img = ax[i].matshow(datatest, cmap=mycmap, vmin=-3, vmax=3)
    ax[i].scatter(X2,Y2,s=45, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75, edgecolors='white')
    ax[i].scatter(X,Y,s=120, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75, edgecolors='black')
    ax[i].set_xticks(ticks=[0,1,2,3,4], labels=pydefs)
    ax[i].set_yticks(ticks=yticks, labels=regionslist)
    ax[i].set_yticks(ygrid, minor=True)
    ax[i].set_xticks(xgrid, minor=True)
    ax[i].grid(which='minor')
    ax[i].set_title(v)
fig.colorbar(img, ax=ax, pad=0.01)
plt.suptitle('Coefficient Values (0.01 AUC threshold)')
plt.show()

#%% colourplot for each pyrome with dots and stars

aucdata = pd.DataFrame(data=None, index=regionslist, columns=pydefs).astype(float)
for r in regionslist:
    aucdata.loc[r] = dat[r].loc[:,'AUC']

mycmap = plt.cm.get_cmap('seismic')
mycmap.set_bad('grey')

fig, ax = plt.subplots(ncols=5, figsize=(22,12))
i=-1

xgrid = np.arange(-0.5,5.5,1)
xticks = xgrid+0.5

for p in pydefs:
    
    aucpy = pd.DataFrame(data=None, index=regionslist, columns=keyslist).astype(float)
    for k in keyslist:
        aucpy.loc[:,k] = aucdata.loc[:,p]
    
    over85 = aucpy.where(aucpy>0.85)
    nx,ny = over85.shape
    Y,X,values = zip(*[(a,b,over85.iloc[a,b]) for a in range(nx) for b in range(ny)])
    over75 = aucpy.where(aucpy>0.75)
    nx2,ny2 = over75.shape
    Y2,X2,values2 = zip(*[(a,b,over75.iloc[a,b]) for a in range(nx2) for b in range(ny2)])
    
    i = i+1
    datatest = pd.DataFrame(data=None, index=regionslist, columns=keyslist).astype(float)
    for r in regionslist:
        for v in keyslist:
            val = dat[r][v][p]
            datatest.loc[r,v] = val
    
    print(datatest)
    
    img = ax[i].matshow(datatest, cmap=mycmap, vmin=-3, vmax=3)
    ax[i].scatter(X2,Y2,s=45, c=values2, marker='o', cmap=mpl.cm.binary, vmin=0, vmax=0.75, edgecolors='white')
    ax[i].scatter(X,Y,s=120, c=values, marker='*', cmap=mpl.cm.binary_r, vmin=0, vmax=0.75, edgecolors='black')
    ax[i].set_xticks(ticks=[0,1,2,3,4,5], labels=keyslist, rotation=80)
    ax[i].set_yticks(ticks=yticks, labels=regionslist)
    ax[i].set_yticks(ygrid, minor=True)
    ax[i].set_xticks(xgrid, minor=True)
    ax[i].grid(which='minor')
    ax[i].set_title(p)
fig.colorbar(img, ax=ax, pad=0.01)
plt.suptitle('Coefficient Values (0.01 AUC threshold)')
plt.show()  

#%% Get periods data for factors

factorpath1="path_to_file/FactorsLogReg_Alltime2D_Period1.nc"
factordata1 =xr.open_dataset(factorpath1)
print(factordata1)
fwidata01 = factordata1.mean('time')

factorpath3="path_to_file/FactorsLogReg_Alltime2D_Period3.nc"
factordata3 =xr.open_dataset(factorpath3)
print(factordata3)
fwidata03 = factordata3.mean('time')

fwidata11 = fwidata01.where(pyromes.refc > 0)
fwidatapy1 = fwidata11.drop(['popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND'])
fwidatapy1['SHRUBS'] = fwidata11['SHRUBS-BD'] + fwidata11['SHRUBS-BE'] + fwidata11['SHRUBS-ND'] + fwidata11['SHRUBS-NE']
fwidatapy1['TREES'] = fwidata11['TREES-BD'] + fwidata11['TREES-BE'] + fwidata11['TREES-ND'] + fwidata11['TREES-NE']
fwidatapy1['GRASS_MAN'] = fwidata11['GRASS-MAN']
fwidatapy1['GRASS_NAT'] = fwidata11['GRASS-NAT']
fwidatapy1 = fwidatapy1.drop(['SNOWICE', 'TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','GRASS-MAN','GRASS-NAT'])
fwidatapy1 = fwidatapy1.drop(['t2mmean', 't2mmax', 'fwimean', 'fwimax', 'tpsum', 'popd', 'BARE', 'BUILT'])

fwidata13 = fwidata03.where(pyromes.refc > 0)
fwidatapy3 = fwidata13.drop(['popc', 'spatial_ref', 'WATER_INLAND', 'WATER_OCEAN', 'WATER', 'LAND'])
fwidatapy3['SHRUBS'] = fwidata13['SHRUBS-BD'] + fwidata13['SHRUBS-BE'] + fwidata13['SHRUBS-ND'] + fwidata13['SHRUBS-NE']
fwidatapy3['TREES'] = fwidata13['TREES-BD'] + fwidata13['TREES-BE'] + fwidata13['TREES-ND'] + fwidata13['TREES-NE']
fwidatapy3['GRASS_MAN'] = fwidata13['GRASS-MAN']
fwidatapy3['GRASS_NAT'] = fwidata13['GRASS-NAT']
fwidatapy3 = fwidatapy3.drop(['SNOWICE', 'TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','GRASS-MAN','GRASS-NAT'])
fwidatapy3 = fwidatapy3.drop(['t2mmean', 't2mmax', 'fwimean', 'fwimax', 'tpsum', 'popd', 'BARE', 'BUILT'])

#%% use regionmask.defined_regions.giorgi, and load dictionary of models

with open('path_to_file/RegionsBootstrapFewVariables_01threshP_GFED.pkl', 'rb') as f:
    modeldict = pickle.load(f)
    
pydefs = ['py1', 'py2', 'py3', 'py4', 'py5']
keyslist = list(fwidatapy3.keys())
regionslist = ['BONA', 'TENA', 'CEAM', 'NHSA', 'SHSA', 'EURO', 'MIDE', 'NHAF', 'SHAF', 'BOAS', 'CEAS', 'SEAS', 'EQAS', 'AUST']
columnheaders = ['LRmodel', 'AUC'] + keyslist

#%% Function to make Xarray DS into Pandas DF for regression

def pdconvert(indata):
    
    varnames = list(indata.keys())
    #print(varnames)
    
    for i in list(range(0, len(varnames))):
        
        dataarr = indata[varnames[i]]
    
        # make data into just 1 numpy dimension, remove nans
        stackedfactors = dataarr.stack(z = ('lon','lat'))
        stackedfactors2 = stackedfactors.drop(['lon', 'lat'])
        #stackedfactors3 = stackedfactors2.dropna(dim='z', how='all')
        
        if i == 0:
            # now convert numpy array to pandas df
            dfout = pd.DataFrame(stackedfactors2, columns=[varnames[i]])
        else:
            dftemp = pd.DataFrame(stackedfactors2, columns=[varnames[i]])
            dfout = pd.concat([dfout, dftemp], axis=1)
    
    return dfout # original DS as a 2D DF, variables as columns


#%% 7 Function to make Pandas DF back into Xarray DS Predictions

def xrpredict(originaldata, newdata, pyrome):

    stackedfactors = originaldata.stack(z = ('lon','lat'))
    
    dfnew = pd.DataFrame(newdata, columns=['p{}'.format(pyrome)])
    
    dfcoords2 = pd.DataFrame(stackedfactors.lon, columns=['lon'])
    dfcoords3 = pd.DataFrame(stackedfactors.lat, columns=['lat'])
    
    dffinal = pd.concat([dfcoords2, dfcoords3, dfnew], axis=1)
    #print(dffinal)
    
    dfreindexed = dffinal.set_index(['lat','lon' ])
    dftoxr = dfreindexed.to_xarray()
    
    return dftoxr

#%% Which factors are needed for each model?

pydefs = ['py1', 'py2', 'py3', 'py4', 'py5']
modelcolumns = pydefs + ['factors']
modelfactors_df = pd.DataFrame(columns=modelcolumns, index=regionslist)

for reg in regionslist:
    modelfactors = list((modeldict[reg].drop(['LRmodel', 'AUC'], axis=1).dropna(axis=1, how='all')).columns.values)
    modelfactors_df.loc[reg,'factors'] = modelfactors
    for py in pydefs:
        modelfactors_df.loc[reg,py] = list(modeldict[reg].loc[py].drop(['LRmodel', 'AUC']).dropna(how='all').index.values)
        
#%% What are the changes in each factor/region?

regn=0
for reg in regionslist:
    print(':')

    print('Region:', reg)
    regn = regn + 1
    
    modelfactors = modelfactors_df.loc[reg, 'factors']
    
    # Calculate original probability in each period
    totalpts = pyromes.refc.where(regions.basis_regions == regn).count().values
    pyslice = pyromes.where(regions.basis_regions == regn)
    mean = fwidatapy.where(regions.basis_regions == regn).dropna('lon', 'all').dropna('lat', 'all')[modelfactors_df.loc[reg, 'factors']].mean()
    std = fwidatapy.where(regions.basis_regions == regn).dropna('lon', 'all').dropna('lat', 'all')[modelfactors_df.loc[reg, 'factors']].std()
    f1 = fwidatapy1[modelfactors_df.loc[reg, 'factors']].where(pyslice.refc > 0).dropna('lon', 'all').dropna('lat', 'all')
    f3 = fwidatapy3[modelfactors_df.loc[reg, 'factors']].where(pyslice.refc > 0).dropna('lon', 'all').dropna('lat', 'all')
    delta_factors = ((f3-f1)/std).mean()
    #print(delta_factors)
    #print((f3-f1).mean())
    print(((f3-f1).mean()/f1.mean())*100)
       


#%%  Run through calculating probability


keyslist = list(fwidatapy.keys())
regionslist = ['BONA', 'TENA', 'CEAM', 'NHSA', 'SHSA', 'EURO', 'MIDE', 'NHAF', 'SHAF', 'BOAS', 'CEAS', 'SEAS', 'EQAS', 'AUST']
columnheaders = ['LRmodel', 'AUC'] + keyslist
ticker=0
bc =0

regn=0

probdata = {}
for r in regionslist:
    probdata[r] = pd.DataFrame(columns=['p(P1)', 'p(P3)', 'E(p(P3)1)', 'E(p(P3)2)'], index=pydefs)

for reg in regionslist:
    print(':')
    print(':')
    print('Region:', reg)
    regn = regn + 1
    
    modelfactors = modelfactors_df.loc[reg, 'factors']
    
    # Calculate original probability in each period
    totalpts = pyromes.refc.where(regions.basis_regions == regn).count().values
    pyslice = pyromes.where(regions.basis_regions == regn)
    for i in list(range(1,6)):
        pycount1 = pyslice.p1c.where(pyslice.p1c==i).count().values
        pycount3 = pyslice.p3c.where(pyslice.p3c==i).count().values
        probdata[reg].loc['py{}'.format(i), 'p(P1)'] = round(pycount1/totalpts,4)
        probdata[reg].loc['py{}'.format(i), 'p(P3)'] = round(pycount3/totalpts,4)
    
    mean = fwidatapy.where(regions.basis_regions == regn).dropna('lon', 'all').dropna('lat', 'all')[modelfactors_df.loc[reg, 'factors']].mean()
    std = fwidatapy.where(regions.basis_regions == regn).dropna('lon', 'all').dropna('lat', 'all')[modelfactors_df.loc[reg, 'factors']].std()
    f1 = fwidatapy1[modelfactors_df.loc[reg, 'factors']].where(pyslice.refc > 0).dropna('lon', 'all').dropna('lat', 'all')
    f3 = fwidatapy3[modelfactors_df.loc[reg, 'factors']].where(pyslice.refc > 0).dropna('lon', 'all').dropna('lat', 'all')
    delta_factors = ((f3-f1)/std).mean()
    print(delta_factors)
    
    for pytype in pydefs:
        
        print(':')
        print(':')
        print(reg, pytype)
        
        modeltest = modeldict[reg].loc[pytype,'LRmodel']
        
        if pd.isna(modeltest) == False:
            
            
            factorsnh = fwidatapy.where(regions.basis_regions == regn)
            
            factorsnhs1 = factorsnh.dropna('lon', 'all')
            factorsnhs2 = factorsnhs1.dropna('lat', 'all')
            
            factorsnhpd = pdconvert(factorsnhs2)
            scaledf = sstats.zscore(factorsnhpd, nan_policy='omit')
            
            result = modeltest.fit(disp=False)
            
            confint = result.conf_int()
            print('::')
            print('beta values')
            print(confint)
            
            pymodelfactors = modelfactors_df.loc[reg,pytype]
            
            ticks = 0
            for var in pymodelfactors:
                if var in list(confint.index):
                    beta_var = confint.loc[var]
                    p = probdata[reg].loc[pytype,'p(P1)']
                    delta = delta_factors[var].values
                    if ticks == 0:
                        k = np.exp(beta_var*delta)
                        ticks = 1
                    else:
                        k = k * np.exp(beta_var*delta)
            
            print('::')
            print('k = ')
            print(k)
            print('::')
            
            newprob = p*k/(1 - p + p*k)
            print('new probability')
            print(newprob)

            
            probdata[reg].loc[pytype,'E(p(P3)1)'] = newprob[0].round(4)
            probdata[reg].loc[pytype,'E(p(P3)2)'] = newprob[1].round(4)

    print('.')
    print(probdata[reg])            

#%% Setup to plot these data

pycolours = ['firebrick', 'orange','yellow', 'royalblue', 'purple']
indexp1 = np.arange(0,10,2)
indexp2 = indexp1 + 1
indexlabs = indexp1 + 0.5
indexp3 = np.arange(0,5,1)    

    
#%% Plot all on one plot ...? P1 and P3

fig, axs = plt.subplots(nrows=3, ncols=7, figsize=(30,15))
i = 0
j = 0
for reg in regionslist:

    # Plot these data
    errorbar_len = np.abs((probdata[reg]['E(p(P3)2)']-probdata[reg]['E(p(P3)1)']).values)
    
    axs[i,j].bar(indexp1, probdata[reg]['p(P1)'], color=pycolours)  
    axs[i,j].bar(indexp2, probdata[reg]['p(P3)'], color=pycolours)  
    axs[i,j].errorbar(indexp2, probdata[reg]['E(p(P3)1)'], yerr=errorbar_len, fmt='none', ecolor='k', elinewidth=3, capsize=6)  
    axs[i,j].set_xticks(indexlabs, pydefs)
    axs[i,j].set_ylim([0, 0.45])
    axs[i,j].set_title(reg, fontsize=20)
    axs[i,j].grid() 
    
    if j<6:
        j = j+1
    else:
        i = i+1

        j = 0   
fig.supylabel('Probability', x=0.08, fontsize=30)                                              
plt.suptitle('Probability of each pyrome in periods 1 and 3 (larger model)', y=0.95, fontsize=30)    
plt.show()  

#%% Plot all on one plot ...? Differences

fig, axs = plt.subplots(nrows=3, ncols=7, figsize=(30,15))
i = 0
j = 0
for reg in regionslist:

    # Plot these data
    errorbar_len = np.abs((probdata[reg]['E(p(P3)2)']-probdata[reg]['E(p(P3)1)']).values)
    orig =  probdata[reg]['p(P1)']
    
    axs[i,j].bar(indexp3, probdata[reg]['p(P3)']-orig, color=pycolours) 
    axs[i,j].errorbar(indexp3, probdata[reg]['E(p(P3)1)']-orig, yerr=errorbar_len, fmt='none', ecolor='k', elinewidth=3, capsize=6)  
    axs[i,j].set_xticks(indexp3, pydefs)
    axs[i,j].set_ylim([-0.155, 0.155])
    axs[i,j].set_title(reg, fontsize=20)
    axs[i,j].axhline(0, color='k')
    axs[i,j].grid() 
    
    if j<6:
        j = j+1
    else:
        i = i+1

        j = 0   
fig.supylabel('Probability Change', x=0.08, fontsize=30)                                              
plt.suptitle('Change in Probability of Each Pyrome from Period 1 to 3 (larger model)', y=0.95, fontsize=30)    
plt.show()  

#%% Plot all on one plot ...? Differences - with grey bars

fig, axs = plt.subplots(nrows=2, ncols=7, figsize=(40,15))
i = 0
j = 0
for reg in regionslist:

    # Plot these data
    errorbar_len = np.abs((probdata[reg]['E(p(P3)2)']-probdata[reg]['E(p(P3)1)']).values)
    orig =  probdata[reg]['p(P1)']
    meanpred = probdata[reg][['E(p(P3)1)','E(p(P3)2)']].mean(axis=1)
    realchange = probdata[reg]['p(P3)']-orig
    predchange = meanpred-orig
    token = realchange*predchange
    newcolours = []
    for k in list(range(0,5)):
        if token.iloc[k] < 0:
            newcolours.append('grey')
        else:
            newcolours.append(pycolours[k])
    
    axs[i,j].bar(indexp3, realchange, color=newcolours) 
    axs[i,j].errorbar(indexp3, probdata[reg]['E(p(P3)1)']-orig, yerr=errorbar_len, fmt='none', ecolor='k', elinewidth=3, capsize=6)  
    axs[i,j].set_xticks(indexp3, pydefs, fontsize=20)
    #axs[i,j].set_yticks([-0.15, -0.10, -0.05, 0, 0.05, 0.10], ['-0.15', '-0.10', '-0.05', '0.00', '0.05', '0.10'], fontsize=20)
    axs[i,j].set_ylim([-0.155, 0.105])
    axs[i,j].tick_params(axis="y", labelsize=20)
    axs[i,j].set_title(reg, fontsize=25)
    axs[i,j].axhline(0, color='k')
    axs[i,j].grid() 
    
    if j<6:
        j = j+1
    else:
        i = i+1

        j = 0   
fig.supylabel('Probability Change', x=0.08, fontsize=30)                                              
#plt.suptitle('Change in Probability of Each Pyrome from Period 1 to 3', y=0.95, fontsize=30)    
plt.show()  
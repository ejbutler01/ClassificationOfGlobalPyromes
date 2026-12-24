#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 15:04:21 2026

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
#import regionmask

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
# fwidatapy['SHRUBS_BE'] = fwidata1['SHRUBS-BE']
# fwidatapy['SHRUBS_ND'] = fwidata1['SHRUBS-ND']
# fwidatapy['SHRUBS_NE'] = fwidata1['SHRUBS-NE']

fwidatapy['GRASS_MAN'] = fwidata1['GRASS-MAN']
fwidatapy['GRASS_NAT'] = fwidata1['GRASS-NAT']

fwidatapy = fwidatapy.drop(['SNOWICE', 'TREES-BD','TREES-BE','TREES-ND','TREES-NE','SHRUBS-BD','SHRUBS-BE','SHRUBS-ND','SHRUBS-NE','GRASS-MAN','GRASS-NAT'])
fwidatapy = fwidatapy.drop(['t2mmean', 't2mmax', 'fwimean', 'fwimax', 'tpsum', 'BARE', 'BUILT', 'popd'])

#%% Function to make Xarray DS into Pandas DF for regression

def pdconvert(indata):
    
    varnames = list(indata.keys())
    print(varnames)
    
    for i in list(range(0, len(varnames))):
        
        dataarr = indata[varnames[i]]
    
        # make data into just 1 numpy dimension, remove nans
        stackedfactors = dataarr.stack(z = ('lon','lat'))
        stackedfactors2 = stackedfactors.drop(['lon', 'lat'])
        stackedfactors3 = stackedfactors2.dropna(dim='z', how='all')
        
        if i == 0:
            # now convert numpy array to pandas df
            dfout = pd.DataFrame(stackedfactors3, columns=[varnames[i]])
        else:
            dftemp = pd.DataFrame(stackedfactors3, columns=[varnames[i]])
            dfout = pd.concat([dfout, dftemp], axis=1)
    
    return dfout # original DS as a 2D DF, variables as columns

#%% Test regionmask

# use GFED 5.1 regions

regionspath =  "path_to_file/GFED5.1_regional_mask_pixel.nc"
regions = xr.open_dataset(regionspath)

#%% LOGREG function for Pyromes in regions

def logreg_region(pyn, maskidx, factorsdata, ordered_varlist, unordered_varlist):
    
    masksel = regions.basis_regions.where(regions.basis_regions==maskidx)
    
    # Slice to latitude band
    pyromesslice = pyromes.where(masksel>0)
    fwislice = factorsdata.where(masksel>0)
    
    # Select pyrome
    pyromeslist = [1,2,3,4,5]
    pydefs = ['py1', 'py2', 'py3', 'py4', 'py5']
    py = pyromeslist[pyn]
    
    #print('RESULTS FOR:', pydefs[pyn])
    listed_vars = []
    auc_1 = 0
    
    for v in ordered_varlist:
        
        listedvars = listed_vars + [v]
        
        listedvarslr = ' + '.join(str(x) for x in listedvars)
        print(listedvarslr)
    
        # Make DF binary pyrome, 1 = in pyrome, 0 = in different pyrome,  NaN = no data
        pydat1 = xr.where(pyromesslice==py, 1, 0)
        #pydat0 = pydat1.where(((pyromesslice.refc>0) & (factorsdata['fwimax'] > -100) & (factorsdata['gdp'] > -100) & (factorsdata['t2mmean'] > -100) & (factorsdata['popd'] > -100) & (factorsdata['SHRUBS'] > -100)))
        pydat0 = pydat1.where(((pyromesslice.refc>0) & (factorsdata['fwimmm'] > -100) & (factorsdata['gdp'] > -100) & (factorsdata['SHRUBS'] > -100)))
        #print(pydat0)
        pypd = pdconvert(pydat0)
        #print(pypd)
    

        # fwi to DF, then group
        fwislice2 = fwislice.where(pydat0.refc>-1)
        fwipd1 = pdconvert(fwislice2[listedvars])
        #print(fwipd1)
        fwipd = sstats.zscore(fwipd1, axis=0)
        datx = pd.concat([pypd, fwipd], axis=1)
        #print(datx)
    
        datx_dummy = pd.concat([pypd, fwipd1], axis=1)

    
        # Split off train/test data
        train = datx.sample(frac=0.8, random_state=42)
        test = datx.drop(train.index)
        train_dummy = datx_dummy.sample(frac=0.8, random_state=42)
        test_dummy = datx_dummy.drop(train_dummy.index)
        
        #print(train)
    
        datapresent = train[listedvars].sum(axis=0)
        #print(datapresent)
    
        y_input_columns = ['refc'] + listedvars
    
        datapresentnot0 = datapresent!=0
    
        print('Data present?', datapresentnot0.all())
    
    
        # only perform logreg on regions with sufficient pyrome data
        npoints_criterion = round(train_dummy.refc.sum()/len(train_dummy), 5)
        # which regions have sufficient factors data?
        factors_npoints = train_dummy[listedvars].gt(0).sum(axis=0) + train_dummy[listedvars].lt(0).sum(axis=0)
        factors_npoints_criterion = round(factors_npoints/len(train_dummy), 5)
        print('Factors npoints criterion', factors_npoints_criterion)
        
        where_both_exist = train_dummy[y_input_columns].gt(0).sum(axis=1) + train_dummy[y_input_columns].lt(0).sum(axis=1)
        #print(where_both_exist)
        where_both_exist_counts = where_both_exist.eq(2).sum()
        where_true_true = round(where_both_exist_counts/len(train_dummy), 10)
        print('Proportion True True:', where_true_true)
        
        where_one_exists_counts = where_both_exist.eq(1).sum()
        where_true_false = round(where_one_exists_counts/len(train_dummy), 5)       
        print('Proportion True False:', where_true_false)
        
        where_none_exist_counts = where_both_exist.eq(0).sum()
        where_false_false = round(where_none_exist_counts/len(train_dummy),5)      
        print('Proportion False False:', where_false_false)
      
    
        # If the Pyrome has sufficient data in the lat band, do regression, else skip
        if npoints_criterion > 0.01 and datapresentnot0.all() == True and where_true_true > 0.001:  
             
            print('Doing Regression here') #'sxxxxxxxxxxxxxxxxxxxxxxxxxxxzdeeeeeeee')
            
            # select the specified fwi measure for logreg
            fwi_type = 'refc ~ {}'.format(listedvarslr)
        
            # fit logistic regression
            log_reg = smf.logit(fwi_type, data=train).fit(disp=0)
            
            # calculate outputsL
            model_1 = log_reg.model
    
            auc = round(roc_auc_score(test.refc, log_reg.predict(test[listedvars])), 4)
            bic_1 = round(log_reg.bic)
            params_1 = log_reg.params.iloc[1:]
            
        else:  
            auc = np.nan
        
            
        if auc > (auc_1+0.01) and log_reg.pvalues[-1:].values < 0.05 : #+0.01):
            auc_1 = auc
            bic = bic_1
            params = params_1
            model = model_1
            listed_vars = listedvars
            
    paramdf = pd.Series(data=None, index=unordered_varlist)
    if auc_1 > 0.5:
        print(auc_1)
        paramdf.loc[listed_vars] = params
        
    else:
        model=np.nan
        auc_1=np.nan
        
    return model, auc_1, paramdf
    
#%% Create dictionary

pydefs = ['py1', 'py2', 'py3', 'py4', 'py5']
keyslist = list(fwidatapy.keys())
regionslist = ['BONA', 'TENA', 'CEAM', 'NHSA', 'SHSA', 'EURO', 'MIDE', 'NHAF', 'SHAF', 'BOAS', 'CEAS', 'SEAS', 'EQAS', 'AUST']
columnheaders = ['LRmodel', 'AUC'] + keyslist

dictionary1 = {}
for r in regionslist:
    dictionary1[r] = {}
    dictionary1[r] = pd.DataFrame(data=None, index=pydefs, columns=columnheaders).astype(float)

# open previous results dictionary
with open('path_to_file/FirstTestRegionsSingleVariables3_Reordered_GFED.pkl', 'rb') as f:
    ordereddict = pickle.load(f)

#%%#%% Run across the pyromes and regions and variables

for i in list(range(0,5)):
    
    print('::')
    print('::')
    print('RESULTS FOR:', pydefs[i])

    for j in list(range(1,15)):
        
        print('For Region:', regionslist[j-1])
        
        regio = regionslist[j-1]
        pyr = pydefs[i]
        varlist = ordereddict[regio][pyr].index.to_list()
        varlist = [s for s in varlist if 't2' not in s]
        varlist = [s for s in varlist if 'tp' not in s]
        varlist = [s for s in varlist if 'BUILT' not in s]
        varlist = [s for s in varlist if 'BARE' not in s]
        varlist = [s for s in varlist if 'popd' not in s]
        varlist = [s for s in varlist if ('fwimean' not in s)]
        varlist = [s for s in varlist if ('fwimax' not in s )]
        varlist = [s for s in varlist if ('SHRUBS_' not in s )]
        varlist = [s for s in varlist if ('TREES_' not in s )]
        varlist = [s for s in varlist if ('SNOW' not in s )]
            
        lr, auc, params = logreg_region(i, j, fwidatapy, varlist, keyslist)
        
        dictionary1[regio].loc[pydefs[i], 'LRmodel'] = lr
        dictionary1[regio].loc[pydefs[i], 'AUC'] = auc
        dictionary1[regio].loc[pydefs[i], keyslist] = params
        
        print('..')

#%% Save dictionary

file = open('path_to_file/RegionsBootstrapFewVariables_01threshP_GFED.pkl', 'wb')
pickle.dump(dictionary1, file)
file.close()

#%%%

xr.plot.pcolormesh(factortestdata.tpsum)
plt.show()

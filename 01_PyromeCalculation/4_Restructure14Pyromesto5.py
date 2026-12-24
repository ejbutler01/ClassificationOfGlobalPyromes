#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul 25 14:13:54 2025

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
import pandas as pd


pyromespath = 'path_to_file/14PyromesPixels_Periods_Final_Fixed.nc'

pyromes = xr.open_dataset(pyromespath)
print(pyromes)

#%% Rearrange into ascending pyrome order

p = ['p1c', 'p2c', 'p3c', 'refc']

for i in list(range(0,4)):

    pyromes1 = xr.where(pyromes[p[i]] == 2, 51, pyromes[p[i]])
    pyromes1 = xr.where(pyromes1 == 10, 52, pyromes1)
    
    pyromes1 = xr.where(pyromes1 == 7, 41, pyromes1)
    pyromes1 = xr.where(pyromes1 == 0, 42, pyromes1)
    pyromes1 = xr.where(pyromes1 == 6, 43, pyromes1)
    
    pyromes1 = xr.where(pyromes1 == 12, 31, pyromes1)
    pyromes1 = xr.where(pyromes1 == 1, 32, pyromes1)
    pyromes1 = xr.where(pyromes1 == 9, 33, pyromes1)
    pyromes1 = xr.where(pyromes1 == 3, 34, pyromes1)
    
    pyromes1 = xr.where(pyromes1 == 4, 21, pyromes1)
    pyromes1 = xr.where(pyromes1 == 11, 22, pyromes1)
    
    pyromes1 = xr.where(pyromes1 == 5, 11, pyromes1)
    pyromes1 = xr.where(pyromes1 == 13, 12, pyromes1)
    pyromes1 = xr.where(pyromes1 == 8, 13, pyromes1)
    
    pyromes[p[i]] = pyromes1

#%%
pyromes.to_netcdf('path_to_file/14PyromesOrdered_Periods_Final.nc')

pyromes5 = pyromes.round(-1)/10
pyromes5.to_netcdf('path_to_file/14PyromesAs5_Periods_Final.nc')

pyromes5 = xr.open_dataset('path_to_file/14PyromesAs5_Periods_Final.nc')
pyromes14 = xr.open_dataset('path_to_file/14PyromesOrdered_Periods_Final.nc')

#%% Plot the 5 version

colourlist = ['firebrick', 'orange','yellow','dodgerblue','purple']
boundslist = np.linspace(0.5, 5.5, 6).tolist()
tickslist = np.linspace(1, 5, 5)
labelslist = ['py{}'.format(round(p)) for p in tickslist]

# colours
cp3 = mpl.colors.ListedColormap(colourlist)
bounds3 = boundslist
n3 = mpl.colors.BoundaryNorm(bounds3, cp3.N)

# Plot
for i in list(range(1,4)):
    ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
    ax.coastlines()
    ax.set_global()
    ax.add_feature(cf.BORDERS)
    cax = xr.plot.pcolormesh(pyromes5['p{}c'.format(i)], cmap=cp3, norm=n3, add_colorbar=False)
    plt.title('5 New Megaclusters Period {}'.format(i))
    plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
    plt.savefig('path_to_file/5Pyromes_P{}.png'.format(i))
    plt.show()

#%% Latitude plot 

types = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
outline=mpe.withStroke(linewidth=19, foreground='black')

# change font sizes
axtick_font = 120
axlabel_font = 140
legend_font = 130

ax=plt.axes([0.1, 0.1, 8, 16])
#plt.title('Pyromes vs. Latitude for P1-P3 (Very Smoothed)', fontsize=20)
for i in list(range(0,5)):
    print(i)
    datasmooth1 = gaussian_filter1d(pyromes5.p1c.where(pyromes5.p1c == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='dotted', label='P1, {}'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes5.p2c.where(pyromes5.p2c == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='dashed', label='P2, {}'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes5.p3c.where(pyromes5.p3c == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='solid', label='P3, {}'.format(types[i]), color=cols[i])
    
    plt.xlim([-2,1000])
h,l = ax.get_legend_handles_labels()
plt.legend(h, l, fontsize=legend_font)
plt.xlabel('Density', fontsize=axlabel_font)
plt.ylabel('Latitude', fontsize=axlabel_font)
plt.xticks(fontsize=axtick_font)
plt.yticks(fontsize=axtick_font)
plt.grid()
plt.show()
#%% Print the numbers in each period

print('Period 1:', pyromes5.p1c.count().values)
print('Period 2:', pyromes5.p2c.count().values)
print('Period 3:', pyromes5.p3c.count().values)

#%% Find the individual pyromes per period

headers = ['P1', 'P2', 'P3']
types = ['py1', 'py2', 'py3', 'py4', 'py5']

summary5 = pd.DataFrame(data=None, index=types, columns=headers).astype(float)
j =0

for t in types:
    j = j+1
    summary5.loc[t,'P1'] = pyromes5.p1c.where(pyromes5.p1c==j).count().values
    summary5.loc[t,'P2'] = pyromes5.p2c.where(pyromes5.p2c==j).count().values
    summary5.loc[t,'P3'] = pyromes5.p3c.where(pyromes5.p3c==j).count().values

print(summary5)

#%% summary for 14 version
headers = ['P1', 'P2', 'P3']
types2 = ['1a', '1b', '1c', '2a', '2b', '3a', '3b', '3c', '3d', '4a', '4b', '4c', '5a', '5b']
codes = [11,12,13,21,22,31,32,33,34,41,42,43,51,52]

summary14 = pd.DataFrame(data=None, index=types2, columns=headers).astype(float)
j =-1

for t in types2:
    j = j+1
    n = codes[j]
    summary14.loc[t,'P1'] = pyromes14.p1c.where(pyromes14.p1c==n).count().values
    summary14.loc[t,'P2'] = pyromes14.p2c.where(pyromes14.p2c==n).count().values
    summary14.loc[t,'P3'] = pyromes14.p3c.where(pyromes14.p3c==n).count().values

print(summary14)
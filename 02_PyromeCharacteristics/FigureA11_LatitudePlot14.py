#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jul  3 15:34:21 2025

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
pyromespath = "path_to_file/14PyromesOrdered.nc"
pyromes = xr.open_dataset(pyromespath)
print(pyromes)


#%% Latitude plot 


types = ['1a','1b','1c', '2a','2b', '3a','3b','3c','3d', '4a','4b','4c', '5a','5b']
cols = ['firebrick', 'firebrick', 'firebrick',  'orange', 'orange', 
        'yellow', 'yellow', 'yellow', 'yellow', 
        'dodgerblue','dodgerblue','dodgerblue', 'purple','purple']
pynumbers = [11,12,13, 21,22, 31,32,33,34, 41,42,43, 51,52]
outline=mpe.withStroke(linewidth=19, foreground='black')

# change font sizes
axtick_font = 120
axlabel_font = 140
legend_font = 130

ax=plt.axes([0.1, 0.1, 8, 16])
#plt.title('Pyromes vs. Latitude for P1-P3', fontsize=20)
for i in list(range(0,14)):
    print(i)
    pynum = pynumbers[i]
    
    if str(pynum)[-1] == '1':
        style = 'solid'
    if str(pynum)[-1] == '2':
        style = 'dashdot'
    if str(pynum)[-1] == '3':
        style = 'dashed'
    if str(pynum)[-1] == '4':
        style = 'dotted'
    
    datasmooth1 = gaussian_filter1d(pyromes.refc.where(pyromes.refc == pynum).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle=style, label=types[i], color=cols[i])
    plt.xlim([-0.5,800])
h,l = ax.get_legend_handles_labels()
plt.legend(h, l, fontsize=legend_font)
plt.xlabel('Density', fontsize=axlabel_font)
plt.ylabel('Latitude', fontsize=axlabel_font)
plt.xticks(fontsize=axtick_font)
plt.yticks(fontsize=axtick_font)
plt.grid()
plt.show()
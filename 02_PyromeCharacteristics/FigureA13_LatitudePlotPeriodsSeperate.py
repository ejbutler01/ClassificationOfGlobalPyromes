#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug 21 11:29:58 2026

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

pyromes = xr.open_dataset('path_to_file/14PyromesAs5_Periods_Final.nc')

#%%
colourlist = ['firebrick', 'orange','yellow','dodgerblue','purple']
boundslist = np.linspace(0.5, 5.5, 6).tolist()
tickslist = np.linspace(1, 5, 5)
labelslist = ['py{}'.format(round(p)) for p in tickslist]

# colours
cp3 = mpl.colors.ListedColormap(colourlist)
bounds3 = boundslist
n3 = mpl.colors.BoundaryNorm(bounds3, cp3.N)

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
    datasmooth1 = gaussian_filter1d(pyromes.p1c.where(pyromes.p1c == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='dotted', label='P1, {}'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes.p2c.where(pyromes.p2c == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='dashed', label='P2, {}'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes.p3c.where(pyromes.p3c == i+1).count('x'), sigma=30)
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


#%% Latitude plot (seperate pyromes) -  basic figure

gs = gridspec.GridSpec(1,50)
fig = plt.figure(figsize=(60, 30))
axs = [plt.subplot(gs[0, 10*i : 10*i+9]) for i in list(range(0,5))]


types = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
outline=mpe.withStroke(linewidth=7, foreground='black')

# change font sizes
axtick_font = 120
axlabel_font = 140
legend_font = 40

#plt.title('Pyromes vs. Latitude for P1-P3 (Very Smoothed)', fontsize=20)
for i in list(range(0,5)):
    print(i)
    datasmooth1 = gaussian_filter1d(pyromes.p1c.where(pyromes.p1c == i+1).count('x'), sigma=30)
    axs[i].plot(datasmooth1, pyromes.y, linewidth = 5, path_effects=[outline], linestyle='dotted', label='{}, 1982-93'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes.p2c.where(pyromes.p2c == i+1).count('x'), sigma=30)
    axs[i].plot(datasmooth1, pyromes.y, linewidth = 5, path_effects=[outline], linestyle='dashed', label='{}, 1995-2006'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes.p3c.where(pyromes.p3c == i+1).count('x'), sigma=30)
    axs[i].plot(datasmooth1, pyromes.y, linewidth = 5, path_effects=[outline], linestyle='solid', label='{}, 2007-18'.format(types[i]), color=cols[i])
    
    axs[i].set_xlim([-2,1000])
    h,l = axs[i].get_legend_handles_labels()
    axs[i].legend(h, l, fontsize=legend_font)
    #axs[i].set_xticks(fontsize=axtick_font)
    #axs[i].set_yticks(fontsize=axtick_font)
    axs[i].grid()
    
#axs[i].xlabel('Density', fontsize=axlabel_font)
#axs[i].ylabel('Latitude', fontsize=axlabel_font)
plt.show()

#%% Latitude plot (seperate pyromes) - variable widths figure

#gs = gridspec.GridSpec(1,34)
#gs = gridspec.GridSpec(1, 64)
gs = gridspec.GridSpec(1, 98)
fig = plt.figure(figsize=(65, 28))
#divider = [0, 4, 5, 13, 14, 18, 19, 25, 26, 34]
#divider = [0, 8, 9, 25, 26, 34, 35, 47, 48, 64]
divider = [0, 12, 14, 38, 40, 52, 54, 72, 74, 98]
axs = [plt.subplot(gs[0, divider[2*i] : divider[2*i+1]]) for i in list(range(0,5))]
xlims = [400, 800, 400, 600, 800]
xticks = [[0, 100, 200, 300],
          [0, 100, 200, 300, 400, 500, 600, 700],
          [0, 100, 200, 300],
          [0, 100, 200, 300, 400, 500],
          [0, 100, 200, 300, 400, 500, 600, 700]]
yticks = [80, 60, 40, 20, 0, -20, -40, -60]

types = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow','dodgerblue','purple']
outline=mpe.withStroke(linewidth=7, foreground='black')
subplot = ['a)  py1', 'b)  py2', 'c)  py3', 'd)  py4', 'e)  py5']

# change font sizes
axtick_font = 37
axlabel_font = 45
legend_font = 37

#plt.title('Pyromes vs. Latitude for P1-P3 (Very Smoothed)', fontsize=20)
for i in list(range(0,5)):
    print(i)
    datasmooth1 = gaussian_filter1d(pyromes.p1c.where(pyromes.p1c == i+1).count('x'), sigma=30)
    axs[i].plot(datasmooth1, pyromes.y, linewidth = 5, path_effects=[outline], linestyle='dotted', label='1982-93'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes.p2c.where(pyromes.p2c == i+1).count('x'), sigma=30)
    axs[i].plot(datasmooth1, pyromes.y, linewidth = 5, path_effects=[outline], linestyle='dashed', label='1995-2006'.format(types[i]), color=cols[i])
    
    datasmooth1 = gaussian_filter1d(pyromes.p3c.where(pyromes.p3c == i+1).count('x'), sigma=30)
    axs[i].plot(datasmooth1, pyromes.y, linewidth = 5, path_effects=[outline], linestyle='solid', label='2007-18'.format(types[i]), color=cols[i])
    
    axs[i].set_xlim([-2,xlims[i]])
    h,l = axs[i].get_legend_handles_labels()
    axs[i].legend(h, l, fontsize=legend_font)
    axs[i].set_xticks(xticks[i], xticks[i], fontsize=axtick_font)
    axs[i].set_yticks(yticks, yticks, fontsize=axtick_font)
    axs[i].grid()
    axs[i].set_title(subplot[i], loc='left', fontsize=axlabel_font)
    
axs[2].set_xlabel('Density', labelpad=15, fontsize=axlabel_font)
axs[0].set_ylabel('Latitude', labelpad=10, fontsize=axlabel_font)
plt.show()




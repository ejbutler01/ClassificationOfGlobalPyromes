#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 17 16:28:03 2026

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
from scipy.ndimage import gaussian_filter1d


pyromespath = 'path_to_file/14PyromesAs5.nc'

pyromes = xr.open_dataset(pyromespath)
print(pyromes)

pycharspath = 'path_to_file/4characteristics_PIXEL_FINAL2_AT.nc'
refdata = xr.open_dataset(pycharspath).drop('quantile')

pyref = pyromes.refc
refdata2 = refdata.where(pyref>0)

#%%

gs = gridspec.GridSpec(2,24)

types = ['py1', 'py2', 'py3', 'py4', 'py5']
cols = ['firebrick', 'orange','yellow', 'dodgerblue', 'purple']
outline=mpe.withStroke(linewidth=6, foreground='black')
latitudes = np.arange(-60, 100, 20)
latlabs = [str(n) for n in latitudes]
densities = np.arange(0, 1200, 200)
denslabs = [str(n) for n in densities]

# colourbar
cticks = np.arange(0.5, 6.5, 1)
clabticks = cticks[:-1] + 0.5
cp3 = mpl.colors.ListedColormap(cols)
bounds3 = cticks
n3 = mpl.colors.BoundaryNorm(bounds3, cp3.N)

# change font sizes
axtick_font = 25
axlabel_font = 30
legend_font = 30
title_font = 35

fig = plt.figure(figsize=(50, 30))
axs1 = plt.subplot(gs[0, 1: 17], projection=ccrs.PlateCarree())
axs2 = plt.subplot(gs[0, 18:23])

# a map
axs1.set_extent([-180, 180, 85, -62])
axs1.coastlines()
axs1.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(pyromes.refc, ax=axs1, cmap=cp3, norm=n3, add_colorbar=False)
axs1.set_title('a)', loc='left', fontsize=title_font)

# b latitude plot
for i in list(range(0,5)):
    print(i)
    datasmooth1 = gaussian_filter1d(pyromes.refc.where(pyromes.refc == i+1).count('x'), sigma=30)
    axs2.plot(datasmooth1, pyromes.y, linewidth = 4, path_effects=[outline], linestyle='solid', label=types[i], color=cols[i])
    axs2.set_xlim([-0.5,1200])
h,l = axs2.get_legend_handles_labels()
axs2.legend(h, l, fontsize=legend_font)
axs2.set_xlabel('Counts', fontsize=axlabel_font)
axs2.set_ylabel('Latitude', fontsize=axlabel_font)
axs2.set_xticks(densities, denslabs, fontsize=axtick_font)
axs2.set_yticks(latitudes, latlabs, fontsize=axtick_font)
axs2.grid()
axs2.set_ylim([-62, 85])
axs2.set_title('b)', loc='left', fontsize=title_font)

# add colourbar
cbar_ax = fig.add_axes([0.12, 0.54, 0.01, 0.34])
plt.colorbar(cax, cax=cbar_ax, ticks=clabticks).ax.set_yticklabels(types, fontsize=legend_font)

quantls = [0.05, 0.25, 0.5, 0.75, 0.95]

titlesize = title_font
axislabelsize = axlabel_font
ticklabels = axtick_font

axs3 = plt.subplot(gs[1, 0:5])
axs4 = plt.subplot(gs[1, 6:11])
axs5 = plt.subplot(gs[1, 12:17])
axs6 = plt.subplot(gs[1, 18:23])

# c Burned Area
axs3.grid()
for i in list(range(0,5)):
    appyrs = refdata2.burned_area.where(pyref==i+1)
    print(i)
    appyrsQ = appyrs.quantile(quantls)*100
    axs3.plot([i+1]*5, appyrsQ, color=cols[i])
    patchheight = appyrsQ.sel(quantile=0.75)-appyrsQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, appyrsQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs3.add_patch(box)
    axs3.plot([i+0.77, i+1.25], [appyrsQ.sel(quantile=0.5)]*2, color='black')

axs3.tick_params(axis='both', which='major', labelsize=ticklabels)
axs3.set_yscale('log')
axs3.set_ylabel('BA (%)', fontsize=axislabelsize)
axs3.set_xticks(clabticks, types, fontsize=axtick_font)
axs3.set_title('c)', loc='left', fontsize=titlesize)

# d Fire Size
axs4.grid()
for i in list(range(0,5)):
    firssn = refdata2.fire_size.where(pyref==i+1)
    print(i)
    firssnQ = firssn.quantile(quantls)
    axs4.plot([i+1]*5, firssnQ, color=cols[i])
    patchheight = firssnQ.sel(quantile=0.75)-firssnQ.sel(quantile=0.25)
    box = mpl.patches.Rectangle((i+0.75, firssnQ.sel(quantile=0.25)), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs4.add_patch(box)
    axs4.plot([i+0.77, i+1.25], [firssnQ.sel(quantile=0.5)]*2, color='black')

axs4.tick_params(axis='both', which='major', labelsize=ticklabels)    
axs4.set_yscale('log')
axs4.set_ylabel('FS ($km^2$)', fontsize=axislabelsize)
axs4.set_xticks(clabticks, types, fontsize=axtick_font)
axs4.set_title('d)', loc='left', fontsize=titlesize)

# e FireSeason
axs5.grid()
for i in list(range(0,5)):
    prpbn = refdata2.fire_season.where(pyref==i+1)
    print(i)
    prpbnQ = prpbn.quantile(quantls)
    axs5.plot([i+1]*5, prpbnQ, color=cols[i])
    patchheight = prpbnQ.sel(quantile=0.75)-prpbnQ.sel(quantile=0.25)
    ypatch = prpbnQ.sel(quantile=0.25)
    if patchheight<1:
        patchheight=0.1
        ypatch = prpbnQ.sel(quantile=0.25)-0.05
    if patchheight ==1:
        patchheight=1.05
        ypatch = prpbnQ.sel(quantile=0.25)-0.05
    box = mpl.patches.Rectangle((i+0.75, ypatch), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs5.add_patch(box)
    axs5.plot([i+0.77, i+1.25], [prpbnQ.sel(quantile=0.5)]*2, color='black')

axs5.tick_params(axis='both', which='major', labelsize=ticklabels)
axs5.set_ylabel('FSL (months)', fontsize=axislabelsize)
axs5.set_xticks(clabticks, types, fontsize=axtick_font)
axs5.set_title('e)', loc='left', fontsize=titlesize)

# f Return Time
axs6.grid()
for i in list(range(0,5)):
    mfisz = refdata2.return_time.where(pyref==i+1)
    print(i)
    mfiszQ = mfisz.quantile(quantls)
    axs6.plot([i+1]*5, mfiszQ, color=cols[i])
    patchheight = mfiszQ.sel(quantile=0.75)-mfiszQ.sel(quantile=0.25)
    ypatch = mfiszQ.sel(quantile=0.25)
    if patchheight < 1:
        patchheight=0.7
        ypatch = mfiszQ.sel(quantile=0.25)-0.35
    box = mpl.patches.Rectangle((i+0.75, ypatch), 0.5, patchheight, edgecolor='black', facecolor=cols[i])
    axs6.add_patch(box)
    axs6.plot([i+0.77, i+1.25], [mfiszQ.sel(quantile=0.5)]*2, color='black')

axs6.tick_params(axis='both', which='major', labelsize=ticklabels)
#axs[1,1].set_yscale('log')
axs6.set_ylabel('RT (years)', fontsize=axislabelsize)
axs6.set_xticks(clabticks, types, fontsize=axtick_font)
axs6.set_title('f)', loc='left', fontsize=titlesize)

plt.show()


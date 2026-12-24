#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 16:54:06 2026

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
import matplotlib.ticker as mticker
import matplotlib.cm as cm

import pickle

avhrr_firesize_path = "path_to_file/FIRESIZE_1982-2018_0day.nc"
avhrr_firesize = xr.open_dataset(avhrr_firesize_path)

avhrr_ba_path = 'path_to_file/1982-2018_ESACCI-L3S_FIRE-BA-AVHRR-LTDR-fv1.1.nc' 
avhrr_ba = xr.open_dataset(avhrr_ba_path)

modis_firesize_path = "path_to_file/2001-2018_ModisFS_ALLREGIONS_Regrid_Laf.nc"
modis_firesize = xr.open_dataset(modis_firesize_path).rename({'lon':'x', 'lat':'y'})

modis_ba_path = "path_to_file/BA_New_ALLTIME.nc"
modis_ba = xr.open_dataset(modis_ba_path).rename({'lon':'x', 'lat':'y'})

modis_bd_path = "path_to_file/BA_BurnDatePixel_2001.nc"
modis_bd = xr.open_dataset(modis_bd_path).rename({'lon':'x', 'lat':'y'})

#%% Select Small area

avhrrfs = avhrr_firesize.firearea.sel(x=slice(-53, -48), y=slice(-8,-13))*(1e-6)
avhrrba = avhrr_ba.burned_area.sel(x=slice(-53, -48), y=slice(-8,-13))*(1e-6)
avhrrbd = avhrr_ba.burn_date.sel(x=slice(-53, -48), y=slice(-8,-13))
modisfs = modis_firesize.firearea.sel(x=slice(-53, -48), y=slice(-8,-13))*(0.25)
modisba = modis_ba.burned_area.sel(x=slice(-53, -48), y=slice(-8,-13))*(0.25)
modisbd = modis_bd.burn_date.sel(x=slice(-53, -48), y=slice(-8,-13))

#%% Plot

afs = 20 # abcd font size
sfs = 18 # subtitle fontsize
tfs = 16 # ticks fontsize
cfs = 18 # colourbar fontsize

M = "2001-09-01"

tmin = 240
tmax = 280

vmin = 0
vmax = 30

smin = 0
smax = 2500

xtix = [-53, -52.5, -52, -51.5, -51, -50.5, -50, -49.5, -49, -48.5, -48]
ytix = [-8, -8.5, -9, -9.5, -10, -10.5, -11, -11.5, -12, -12.5, -13]

fig, axs = plt.subplots(nrows=2, ncols=3, subplot_kw={'projection':ccrs.PlateCarree()}, figsize=(20, 14))
#fig.suptitle('Comparison of burn_date and fire_size in MODIS, MODISregrid, and AVHRR data', fontsize='xx-large', fontweight='bold')

# Plot all AVHRR (top row)
xr.plot.pcolormesh(avhrrba.sel(time=M).where(avhrrba.sel(time=M)>0), cmap=plt.cm.viridis, vmax=vmax,vmin=vmin, ax=axs[0,0], add_colorbar=False)
axs[0,0].set_title('FireCCILT11 burned area', fontsize=sfs)
axs[0,0].set_title('a)', loc='left', fontsize=afs)
axs[0,0].coastlines()
gl2= axs[0,0].gridlines()
gl2.xlocator = mticker.FixedLocator(xtix)
gl2.ylocator = mticker.FixedLocator(ytix)
axs[0,0].set_xticks([-52, -50, -48])
axs[0,0].set_yticks([-8, -10, -12])
axs[0,0].set_ylabel('')
axs[0,0].set_xlabel('')

xr.plot.pcolormesh(avhrrbd.sel(time=M).where(avhrrbd.sel(time=M)>0), cmap=plt.cm.jet, vmax=tmax,vmin=tmin, ax=axs[0,1], add_colorbar=False)
axs[0,1].set_title('FireCCILT11 burn date', fontsize=sfs)
axs[0,1].set_title('b)', loc='left', fontsize=afs)
axs[0,1].coastlines()
gl2= axs[0,1].gridlines()
gl2.xlocator = mticker.FixedLocator(xtix)
gl2.ylocator = mticker.FixedLocator(ytix)
axs[0,1].set_xticks([-52, -50, -48])
axs[0,1].set_yticks([-8, -10, -12])
axs[0,1].set_ylabel('')
axs[0,1].set_xlabel('')

xr.plot.pcolormesh(avhrrfs.sel(time=M).where(avhrrfs.sel(time=M)>0), cmap=plt.cm.gnuplot_r, vmax=smax,vmin=smin, ax=axs[0,2], add_colorbar=False)
axs[0,2].set_title('FireCCILT11 fire size', fontsize=sfs)
axs[0,2].set_title('c)', loc='left', fontsize=afs)
axs[0,2].coastlines()
gl1 = axs[0,2].gridlines()
gl1.xlocator = mticker.FixedLocator(xtix)
gl1.ylocator = mticker.FixedLocator(ytix)
axs[0,2].set_xticks([-52, -50, -48])
axs[0,2].set_yticks([-8, -10, -12])
axs[0,2].set_ylabel('')
axs[0,2].set_xlabel('')


# Plot all MODIS (bottom row)
xr.plot.pcolormesh(modisba.sel(time=M), cmap=plt.cm.viridis, vmax=vmax,vmin=vmin, ax=axs[1,0], add_colorbar=False)
axs[1,0].set_title('MCD64A1 burned area', fontsize=sfs)
axs[1,0].set_title('d)', loc='left', fontsize=afs)
axs[1,0].coastlines()
gl2= axs[1,0].gridlines()
gl2.xlocator = mticker.FixedLocator(xtix)
gl2.ylocator = mticker.FixedLocator(ytix)
axs[1,0].set_xticks([-52, -50, -48])
axs[1,0].set_yticks([-8, -10, -12])
axs[1,0].set_ylabel('')
axs[1,0].set_xlabel('')

xr.plot.pcolormesh(modisbd.sel(time=M), cmap=plt.cm.jet, vmax=tmax,vmin=tmin, ax=axs[1,1], add_colorbar=False)
axs[1,1].set_title('MCD64A1 burn date', fontsize=sfs)
axs[1,1].set_title('e)', loc='left', fontsize=afs)
axs[1,1].coastlines()
gl2= axs[1,1].gridlines()
gl2.xlocator = mticker.FixedLocator(xtix)
gl2.ylocator = mticker.FixedLocator(ytix)
axs[1,1].set_xticks([-52, -50, -48])
axs[1,1].set_yticks([-8, -10, -12])
axs[1,1].set_ylabel('')
axs[1,1].set_xlabel('')

xr.plot.pcolormesh(modisfs.sel(time=M).mean('time'), cmap=plt.cm.gnuplot_r, vmax=smax,vmin=smin, ax=axs[1,2], add_colorbar=False)
axs[1,2].set_title('MCD64A1 fire size', fontsize=sfs)
axs[1,2].set_title('f)', loc='left', fontsize=afs)
axs[1,2].coastlines()
gl1 = axs[1,2].gridlines()
gl1.xlocator = mticker.FixedLocator(xtix)
gl1.ylocator = mticker.FixedLocator(ytix)
axs[1,2].set_xticks([-52, -50, -48])
axs[1,2].set_yticks([-8, -10, -12])
axs[1,2].set_ylabel('')
axs[1,2].set_xlabel('')

# make room for colourbars
fig.subplots_adjust(bottom=0.15, top=0.9, left=0.1, right=0.9, wspace=0.05, hspace=0.12)

# colourbar for burned area
cbar_ax = fig.add_axes([0.1, 0.1, 0.25, 0.02])
cbar1 = fig.colorbar(cm.ScalarMappable(cmap=plt.cm.viridis, norm = mpl.colors.Normalize(vmin=vmin, vmax=vmax)),
             cax=cbar_ax,orientation='horizontal')
cbar1.ax.tick_params(labelsize=tfs)
cbar1.set_label(" Burned Area (km sq.)", fontsize=cfs)
# colourbar for burn date
cbar_ax = fig.add_axes([0.375, 0.1, 0.25, 0.02])
cbar2 = fig.colorbar(cm.ScalarMappable(cmap=plt.cm.jet, norm = mpl.colors.Normalize(vmin=tmin, vmax=tmax)),
             cax=cbar_ax,orientation='horizontal')
cbar2.ax.tick_params(labelsize=tfs)
cbar2.set_label("Burn date (day of year)", fontsize=cfs)
# colourbar for fire size
cbar_ax = fig.add_axes([0.65, 0.1, 0.25, 0.02])
cbar3 = fig.colorbar(cm.ScalarMappable(cmap=plt.cm.gnuplot_r, norm = mpl.colors.Normalize(vmin=smin, vmax=smax)),
             cax=cbar_ax,orientation='horizontal')
cbar3.ax.tick_params(labelsize=tfs)
cbar3.set_label("Fire size (km sq.)", fontsize=cfs)
plt.show()






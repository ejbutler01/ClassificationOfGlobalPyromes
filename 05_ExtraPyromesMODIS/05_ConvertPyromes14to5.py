#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 11:45:11 2025

@author: ebutler
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jun 25 18:12:29 2025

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


pyromespath = 'path_to_file/14PyromesPixelsModis_Periods_LafBD_FS7.nc'

pyromes = xr.open_dataset(pyromespath)
print(pyromes)

#%% 

for i in list(range(0,14)):
    print('::')
    print(i)
    print(pyromes.pALLMODISc.where(pyromes.pALLMODISc == i).count())

#%% 

ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
xr.plot.pcolormesh(pyromes.pP3c, cmap=mpl.cm.jet)
plt.show()

#%% Rearrange into ascending pyrome order

pyromes = xr.where(pyromes == 2, 51, pyromes)
pyromes = xr.where(pyromes == 10, 52, pyromes)

pyromes = xr.where(pyromes == 7, 41, pyromes)
pyromes = xr.where(pyromes == 0, 42, pyromes)
pyromes = xr.where(pyromes == 6, 43, pyromes)

pyromes = xr.where(pyromes == 12, 31, pyromes)
pyromes = xr.where(pyromes == 1, 32, pyromes)
pyromes = xr.where(pyromes == 9, 33, pyromes)
pyromes = xr.where(pyromes == 3, 34, pyromes)

pyromes = xr.where(pyromes == 4, 21, pyromes)
pyromes = xr.where(pyromes == 11, 22, pyromes)

pyromes = xr.where(pyromes == 5, 11, pyromes)
pyromes = xr.where(pyromes == 13, 12, pyromes)
pyromes = xr.where(pyromes == 8, 13, pyromes)

pyromes.to_netcdf('path_to_file/14PyromesOrdered_Modis_LafBD_FS7.nc')

pyromes5 = pyromes.round(-1)/10
pyromes5.to_netcdf('path_to_file/14PyromesAs5_Modis_LafBD_FS7.nc')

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
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(pyromes5.pP3c, cmap=cp3, norm=n3, add_colorbar=False)
plt.title('5 Pyromes MODIS P3')
plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
plt.show()

# Plot
ax = plt.axes([0.1, 0.1, 5, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
cax = xr.plot.pcolormesh(pyromes5.pALLMODISc, cmap=cp3, norm=n3, add_colorbar=False)
plt.title('5 Pyromes MODIS alltime')
plt.colorbar(cax, ticks=tickslist).ax.set_yticklabels(labelslist)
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
    datasmooth1 = gaussian_filter1d(pyromes5.pALLMODISc.where(pyromes5.pALLMODISc == i+1).count('x'), sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='solid', label=types[i], color=cols[i])
    plt.xlim([-0.5,1200])
h,l = ax.get_legend_handles_labels()
plt.legend(h, l, fontsize=legend_font)
plt.xlabel('Density', fontsize=axlabel_font)
plt.ylabel('Latitude', fontsize=axlabel_font)
plt.xticks(fontsize=axtick_font)
plt.yticks(fontsize=axtick_font)
plt.grid()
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
    pyrome_cells = pyromes5.where(pyromes5 == i+1).count(['x', 'y'])
    print(i+1, pyrome_cells)
    datasmooth1 = gaussian_filter1d(pyromes5.where(pyromes5 == i+1).count('x')/pyrome_cells, sigma=30)
    plt.plot(datasmooth1, pyromes.y, linewidth = 15, path_effects=[outline], linestyle='solid', label=types[i], color=cols[i])
    plt.xlim([-0.0001,0.0025])
h,l = ax.get_legend_handles_labels()
plt.legend(h, l, fontsize=legend_font)
plt.xlabel('Density', fontsize=axlabel_font)
plt.ylabel('Latitude', fontsize=axlabel_font)
plt.xticks(fontsize=axtick_font)
plt.yticks(fontsize=axtick_font)
plt.grid()
plt.show()

#%%

for i in list(range(1,6)):
    print(pyromes5.pALLMODISc.where(pyromes5.pALLMODISc==i).count())
    
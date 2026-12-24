#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan  7 15:52:06 2025

@author: ebutler
"""

import xarray as xr
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cf
import time
import pickle
import pandas as pd


regionnames = ['Sahel', 'Alaska', 'Canada', 'EastCoast', 'USA', 'Mexico', 'CAm', 'WSAm', 'Brazil', 'Argentina',
               'WAf', 'NAf', 'Gulf', 'Angola', 'Madagascar', 'WEu', 'CEu', 'EEu', 'Kazakhstan', 'Russia', 
               'WestSiberia', 'EastSiberia', 'Mongolia', 'India', 'China', 'SEAsia', 'Pacific', 'Australia', 'NZ']

regionnumbers = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10',
                 '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
                 '21', '22', '23', '24', '25', '26', '27', '28', '29']

columnheads = ['RegionName', 'EastLon', 'WestLon', 'NorthLat', 'SouthLat']

regionsdict = {}

regionsdf = pd.DataFrame(columns=columnheads, index=regionnumbers)

# Initial
regionsdf.loc[regionnumbers[0]] = pd.Series([regionnames[0], 0, 45, 15, -5], index=columnheads) #sahel
regionsdf.loc[regionnumbers[1]] = pd.Series([regionnames[1], -165, -120, 71, 51], index=columnheads) #alaska
# Americas
regionsdf.loc[regionnumbers[2]] = pd.Series([regionnames[2], -120, -75, 71, 51], index=columnheads) #canada
regionsdf.loc[regionnumbers[3]] = pd.Series([regionnames[3], -75, -47, 71, 39], index=columnheads) #eastcoast
regionsdf.loc[regionnumbers[4]] = pd.Series([regionnames[4], -127, -75, 51, 34], index=columnheads) #usa
regionsdf.loc[regionnumbers[5]] = pd.Series([regionnames[5], -118, -66, 34, 17], index=columnheads) #mexico
regionsdf.loc[regionnumbers[6]] = pd.Series([regionnames[6], -100, -48, 17, 0], index=columnheads) #centralamerica
regionsdf.loc[regionnumbers[7]] = pd.Series([regionnames[7], -83, -55, 0, -32], index=columnheads) #westsouthamerica
regionsdf.loc[regionnumbers[8]] = pd.Series([regionnames[8], -55, -34, 0, -36], index=columnheads) #brazil
regionsdf.loc[regionnumbers[9]] = pd.Series([regionnames[9], -80, -55, -32, -57], index=columnheads) #argentina
# Africa
regionsdf.loc[regionnumbers[10]] = pd.Series([regionnames[10], -20, 0, 35, 2], index=columnheads) # west africa
regionsdf.loc[regionnumbers[11]] = pd.Series([regionnames[11], 0, 45, 35, 15], index=columnheads) # north africa
regionsdf.loc[regionnumbers[12]] = pd.Series([regionnames[12], 45, 70, 35, 0], index=columnheads) # gulf
regionsdf.loc[regionnumbers[13]] = pd.Series([regionnames[13], 10, 25, -5, -36], index=columnheads) # angola
regionsdf.loc[regionnumbers[14]] = pd.Series([regionnames[14], 25, 52, -5, -35], index=columnheads) # madagascar
# Eurasia
regionsdf.loc[regionnumbers[15]] = pd.Series([regionnames[15], -25, 0, 70, 35], index=columnheads) # west europe
regionsdf.loc[regionnumbers[16]] = pd.Series([regionnames[16], 0, 25, 70, 35], index=columnheads) # central europe
regionsdf.loc[regionnumbers[17]] = pd.Series([regionnames[17], 25, 50, 70, 35], index=columnheads) # east europe
regionsdf.loc[regionnumbers[18]] = pd.Series([regionnames[18], 50, 70, 75, 35], index=columnheads) # kazakhstan
regionsdf.loc[regionnumbers[19]] = pd.Series([regionnames[19], 70, 95, 75, 40], index=columnheads) # russia
regionsdf.loc[regionnumbers[20]] = pd.Series([regionnames[20], 95, 135, 75, 53], index=columnheads) # west siberia
regionsdf.loc[regionnumbers[21]] = pd.Series([regionnames[21], 135, 179, 73, 53], index=columnheads) # east siberia
regionsdf.loc[regionnumbers[22]] = pd.Series([regionnames[22], 95, 160, 53, 40], index=columnheads) # mongolia
regionsdf.loc[regionnumbers[23]] = pd.Series([regionnames[23], 70, 95, 40, 5], index=columnheads) # india
regionsdf.loc[regionnumbers[24]] = pd.Series([regionnames[24], 95, 143, 40, 22], index=columnheads) # china
regionsdf.loc[regionnumbers[25]] = pd.Series([regionnames[25], 95, 130, 22, -1], index=columnheads) # southeast asia
# Oceania
regionsdf.loc[regionnumbers[26]] = pd.Series([regionnames[26], 98, 165, -1, -14], index=columnheads)
regionsdf.loc[regionnumbers[27]] = pd.Series([regionnames[27], 113, 154, -14, -35], index=columnheads)
regionsdf.loc[regionnumbers[28]] = pd.Series([regionnames[28], 134, 179, -35, -47], index=columnheads)

print(regionsdf)

#%%

# regionsdf.loc[regionnumbers[]] = pd.Series([regionnames[], ,], index=columnheads)

#%% Plot regions on world map

ax = plt.axes([0.1, 0.1, 3, 2],projection=ccrs.PlateCarree())
ax.coastlines()
ax.set_global()
ax.add_feature(cf.BORDERS)
for k in regionsdf.index:
    name, e, w, n, s = regionsdf.loc[k]
    plt.plot([e, w, w, e, e],[n, n, s, s, n],  color='r')
    plt.text(e+(w-e)/4, n-(n-s)/3, k, fontsize=15, weight='demibold', c='navy')
plt.title('Global Boxes')
plt.show()  

#%% Save dictionary

regionsdict = regionsdf.to_dict()

file = open('path_to_file/regions_dataframe.pkl', 'wb')
pickle.dump(regionsdf, file)
file.close()

#%% Save test dictionary

testdict = regionsdf.iloc[0:4]
file = open('path_to_file/test_regions_dictionary.pkl', 'wb')
pickle.dump(testdict, file)
file.close() 
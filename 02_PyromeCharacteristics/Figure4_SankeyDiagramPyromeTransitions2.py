#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug 14 15:28:52 2026

@author: ebutler
"""
#######

#  Only runs in environment: py311plotly !

#######

import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
import matplotlib.patheffects as mpe
import time
from scipy.ndimage import gaussian_filter1d
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
pio.renderers.default = "browser"

# Get Pyromes Data
pyromespath = "path_to_file/14PyromesAs5_Periods_Final.nc"
pyromes = xr.open_dataset(pyromespath).rename({'x':'lon', 'y':'lat'})
print(pyromes)

transpath = "path_to_file/14PyromesAs5_Transitions_Final.nc"
trans = xr.open_dataset(transpath).rename({'x':'lon', 'y':'lat'})
print(trans)

transtable = pd.read_csv('path_to_file/TransitionsTable.csv', index_col='id')
print(transtable)

#%% Count every Type of transition & add to the transitions array

lister = np.arange(0,125,1)

for i in list(range(31,156)):
    count = trans.Type.where(trans.Type==i).count().values
    lister[i-31] = count

#%% Remove period 2 and regroup

table = transtable.drop('Period2', axis=1)

#%%

transtable['counts'] = lister.tolist()

print(transtable)

pylist = ['<b>py1<b>', '<b>py2<b>', '<b>py3<b>', '<b>py4<b>', '<b>py5<b>']
labelslist = pylist*3

#%% colours (and positions)

firebrick = '#B22222'
yellow = '#FFFF00'
orange = '#FFA500'
dodgerblue = '#1E90FF'
purple = '#800080'

a = 0.5
firebricka = ', '.join(str(value) for value in mpl.colors.to_rgba(firebrick, alpha=a))
orangea = ', '.join(str(value) for value in mpl.colors.to_rgba('chocolate', alpha=a))
yellowa = ', '.join(str(value) for value in mpl.colors.to_rgba(yellow, alpha=a))
dodgerbluea = ', '.join(str(value) for value in mpl.colors.to_rgba(dodgerblue, alpha=a))
purplea = ', '.join(str(value) for value in mpl.colors.to_rgba(purple, alpha=a))

colours = ['rgba('+firebricka+')']*5 + ['rgba('+orangea+')']*5 + ['rgba('+yellowa+')']*5 + ['rgba('+dodgerbluea+')']*5 + ['rgba('+purplea+')']*5
colourlist = colours*5

#nodecolours = [firebrick, orange, yellow, dodgerblue, purple]*3
nodecolours = [firebrick, orange, yellow, dodgerblue, purple]*2

#x1 = [0.001]*5 + [0.5]*5 + [0.999]*5
x1 = [0.001]*5 + [0.999]*5
# y is prescribed from counts from the 2 dataframes below (in section 2 below)

# middle of 0.85s - USE THIS Y BELOW
#y7 = [0.03, 0.28, 0.56, 0.75, 0.95,
#      0.03, 0.29, 0.56, 0.75, 0.95,
#      0.03, 0.27, 0.51, 0.69, 0.93]
y7 = [0.03, 0.28, 0.56, 0.75, 0.95,
      0.03, 0.27, 0.51, 0.69, 0.93]

# diagram column labels
#labsx = [0.01, 0.5, 0.99]
#labsy = [1.1, 1.1, 1.1]
#labscol = ['1982-93', '1995-2006', '2007-18']
labsx = [0.01, 0.99]
labsy = [1.1, 1.1]
labscol = ['1982-93', '2007-18']

transtable = transtable.rename({'Period1':'1982-93', 'Period2':'1995-2006', 'Period3':'2007-18'}, axis=1)

#%% Sankey diagram 2 column

df1 = transtable.groupby(['1982-93', '2007-18'])['counts'].sum().reset_index()
df1.columns = ['source', 'target', 'value']
df1['source'] =df1['source'].map({'Py1':'Py1_P1', 'Py2':'Py2_P1', 'Py3':'Py3_P1', 'Py4':'Py4_P1', 'Py5':'Py5_P1'})
df1['target'] =df1['target'].map({'Py1':'Py1_P3', 'Py2':'Py2_P3', 'Py3':'Py3_P3', 'Py4':'Py4_P3', 'Py5':'Py5_P3'})

#for using with 'label' parameter in plotly 
unique_source_target = list(pd.unique(df1[['source', 'target']].values.ravel('K')))

#for assigning unique number to each source and target
mapping_dict = {k: v for v, k in enumerate(unique_source_target)}

#mapping of full data
df1['source'] = df1['source'].map(mapping_dict)
df1['target'] = df1['target'].map(mapping_dict)

#converting full dataframe as list for using with in plotly
links_dict = df1.to_dict(orient='list')

#Sankey Diagram Code 
fig = go.Figure(data=[go.Sankey(
    
    

    node = dict(
      pad = 15,
      thickness = 20,
      line = dict(color = "black", width = 0.5),
      label = labelslist,
      x = x1,
      y = y7
      
    ),
    link = dict(
      source = links_dict["source"],
      target = links_dict["target"],
      value = links_dict["value"],
      color = colourlist
  
  ))])

for i in list(range(0,2)):
    fig.add_annotation(x=labsx[i], y=labsy[i], text=labscol[i], showarrow=False, font=dict(size=18))
fig.update_traces(node_color = nodecolours)
fig.update_layout(font_size=16, width=1000, height=600)
savepath = '/Net/Groups/BGI/people/ebutler/PythonWork/PixelPyromes/NewPeriodsReview/Figures/Sankey_P1P3_only.html'
fig.write_html(savepath, auto_open=False)


#%% Sankey diagram, coloured (3 column original)

#creation of individual data frame 
#1-[Period1]=>[Period2]
df1 = transtable.groupby(['1982-93', '1995-2006'])['counts'].sum().reset_index()
df1.columns = ['source', 'target', 'value']
df1['source'] =df1['source'].map({'Py1':'Py1_P1', 'Py2':'Py2_P1', 'Py3':'Py3_P1', 'Py4':'Py4_P1', 'Py5':'Py5_P1'})
df1['target'] =df1['target'].map({'Py1':'Py1_P2', 'Py2':'Py2_P2', 'Py3':'Py3_P2', 'Py4':'Py4_P2', 'Py5':'Py5_P2'})

#2-[Period2]=>[Period3]
df2 = transtable.groupby(['1995-2006', '2007-18'])['counts'].sum().reset_index()
df2.columns = ['source', 'target', 'value']
df2['source'] =df2['source'].map({'Py1':'Py1_P2', 'Py2':'Py2_P2', 'Py3':'Py3_P2', 'Py4':'Py4_P2', 'Py5':'Py5_P2'})
df2['target'] =df2['target'].map({'Py1':'Py1_P3', 'Py2':'Py2_P3', 'Py3':'Py3_P3', 'Py4':'Py4_P3', 'Py5':'Py5_P3'})

#full data generated using 
all_links = pd.concat([df1, df2], axis=0)

#for using with 'label' parameter in plotly 
unique_source_target = list(pd.unique(all_links[['source', 'target']].values.ravel('K')))

#for assigning unique number to each source and target
mapping_dict = {k: v for v, k in enumerate(unique_source_target)}

#mapping of full data
all_links['source'] = all_links['source'].map(mapping_dict)
all_links['target'] = all_links['target'].map(mapping_dict)

#converting full dataframe as list for using with in plotly
links_dict = all_links.to_dict(orient='list')

#Sankey Diagram Code 
fig = go.Figure(data=[go.Sankey(
    
    

    node = dict(
      pad = 15,
      thickness = 20,
      line = dict(color = "black", width = 0.5),
      label = labelslist,
      x = x1,
      y = y7
      
    ),
    link = dict(
      source = links_dict["source"],
      target = links_dict["target"],
      value = links_dict["value"],
      color = colourlist
  
  ))])

for i in list(range(0,3)):
    fig.add_annotation(x=labsx[i], y=labsy[i], text=labscol[i], showarrow=False, font=dict(size=18))
fig.update_traces(node_color = nodecolours)
fig.update_layout(font_size=16, width=1000, height=600)
savepath = '/Net/Groups/BGI/people/ebutler/PythonWork/PixelPyromes/Figures/Sankey/SankeyFinal5_v2.html'
fig.write_html(savepath, auto_open=False)

#%% Find ratios for prescribing positions

print('Period1')
total = df1.iloc[:,2].sum()
marker = 0
for i in list(range(0,5)):
    i1 = i*5
    i2 = (i+1)*5
    split = df1.iloc[i1:i2, 2].sum()/total
    marker = (split*0.5)*0.85 + marker
    print('py{} begin'.format(i+1), marker)
    marker = (split*0.5)*0.85 + marker + 0.04

print(':')
print('Period2')
marker = 0
for i in list(range(0,5)):
    i1 = i*5
    i2 = (i+1)*5
    split = df2.iloc[i1:i2, 2].sum()/total
    marker = (split*0.5)*0.85 + marker
    print('py{} begin'.format(i+1), marker)
    marker = (split*0.5)*0.85 + marker + 0.04
    
print(':')
print('Period3')
marker = 0
for i in list(range(0,5)):
    split = df2.iloc[i:25:5, 2].sum()/total
    marker = (split*0.5)*0.85 + marker
    print('py{} begin'.format(i+1), marker)
    marker = (split*0.5)*0.85 + marker + 0.04


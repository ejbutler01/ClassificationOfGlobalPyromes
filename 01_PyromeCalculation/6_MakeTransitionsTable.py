#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Aug 19 17:22:31 2025

@author: ebutler
"""

import pandas as pd

data = [['Py1', 'Py1', 'Py1'],
        ['Py2', 'Py1', 'Py1'],
        ['Py3', 'Py1', 'Py1'],
        ['Py4', 'Py1', 'Py1'],
        ['Py5', 'Py1', 'Py1'],
        
        ['Py1', 'Py2', 'Py1'],
        ['Py2', 'Py2', 'Py1'],
        ['Py3', 'Py2', 'Py1'],
        ['Py4', 'Py2', 'Py1'],
        ['Py5', 'Py2', 'Py1'],
        
        ['Py1', 'Py3', 'Py1'],
        ['Py2', 'Py3', 'Py1'],
        ['Py3', 'Py3', 'Py1'],
        ['Py4', 'Py3', 'Py1'],
        ['Py5', 'Py3', 'Py1'],
        
        ['Py1', 'Py4', 'Py1'],
        ['Py2', 'Py4', 'Py1'],
        ['Py3', 'Py4', 'Py1'],
        ['Py4', 'Py4', 'Py1'],
        ['Py5', 'Py4', 'Py1'],
        
        ['Py1', 'Py5', 'Py1'],
        ['Py2', 'Py5', 'Py1'],
        ['Py3', 'Py5', 'Py1'],
        ['Py4', 'Py5', 'Py1'],
        ['Py5', 'Py5', 'Py1'],
        
        ['Py1', 'Py1', 'Py2'],
        ['Py2', 'Py1', 'Py2'],
        ['Py3', 'Py1', 'Py2'],
        ['Py4', 'Py1', 'Py2'],
        ['Py5', 'Py1', 'Py2'],
        
        ['Py1', 'Py2', 'Py2'],
        ['Py2', 'Py2', 'Py2'],
        ['Py3', 'Py2', 'Py2'],
        ['Py4', 'Py2', 'Py2'],
        ['Py5', 'Py2', 'Py2'],
        
        ['Py1', 'Py3', 'Py2'],
        ['Py2', 'Py3', 'Py2'],
        ['Py3', 'Py3', 'Py2'],
        ['Py4', 'Py3', 'Py2'],
        ['Py5', 'Py3', 'Py2'],
        
        ['Py1', 'Py4', 'Py2'],
        ['Py2', 'Py4', 'Py2'],
        ['Py3', 'Py4', 'Py2'],
        ['Py4', 'Py4', 'Py2'],
        ['Py5', 'Py4', 'Py2'],
        
        ['Py1', 'Py5', 'Py2'],
        ['Py2', 'Py5', 'Py2'],
        ['Py3', 'Py5', 'Py2'],
        ['Py4', 'Py5', 'Py2'],
        ['Py5', 'Py5', 'Py2'],
        
        ['Py1', 'Py1', 'Py3'],
        ['Py2', 'Py1', 'Py3'],
        ['Py3', 'Py1', 'Py3'],
        ['Py4', 'Py1', 'Py3'],
        ['Py5', 'Py1', 'Py3'],
        
        ['Py1', 'Py2', 'Py3'],
        ['Py2', 'Py2', 'Py3'],
        ['Py3', 'Py2', 'Py3'],
        ['Py4', 'Py2', 'Py3'],
        ['Py5', 'Py2', 'Py3'],
        
        ['Py1', 'Py3', 'Py3'],
        ['Py2', 'Py3', 'Py3'],
        ['Py3', 'Py3', 'Py3'],
        ['Py4', 'Py3', 'Py3'],
        ['Py5', 'Py3', 'Py3'],
        
        ['Py1', 'Py4', 'Py3'],
        ['Py2', 'Py4', 'Py3'],
        ['Py3', 'Py4', 'Py3'],
        ['Py4', 'Py4', 'Py3'],
        ['Py5', 'Py4', 'Py3'],
        
        ['Py1', 'Py5', 'Py3'],
        ['Py2', 'Py5', 'Py3'],
        ['Py3', 'Py5', 'Py3'],
        ['Py4', 'Py5', 'Py3'],
        ['Py5', 'Py5', 'Py3'],
        
        ['Py1', 'Py1', 'Py4'],
        ['Py2', 'Py1', 'Py4'],
        ['Py3', 'Py1', 'Py4'],
        ['Py4', 'Py1', 'Py4'],
        ['Py5', 'Py1', 'Py4'],
        
        ['Py1', 'Py2', 'Py4'],
        ['Py2', 'Py2', 'Py4'],
        ['Py3', 'Py2', 'Py4'],
        ['Py4', 'Py2', 'Py4'],
        ['Py5', 'Py2', 'Py4'],
        
        ['Py1', 'Py3', 'Py4'],
        ['Py2', 'Py3', 'Py4'],
        ['Py3', 'Py3', 'Py4'],
        ['Py4', 'Py3', 'Py4'],
        ['Py5', 'Py3', 'Py4'],
        
        ['Py1', 'Py4', 'Py4'],
        ['Py2', 'Py4', 'Py4'],
        ['Py3', 'Py4', 'Py4'],
        ['Py4', 'Py4', 'Py4'],
        ['Py5', 'Py4', 'Py4'],
        
        ['Py1', 'Py5', 'Py4'],
        ['Py2', 'Py5', 'Py4'],
        ['Py3', 'Py5', 'Py4'],
        ['Py4', 'Py5', 'Py4'],
        ['Py5', 'Py5', 'Py4'],
        
        ['Py1', 'Py1', 'Py5'],
        ['Py2', 'Py1', 'Py5'],
        ['Py3', 'Py1', 'Py5'],
        ['Py4', 'Py1', 'Py5'],
        ['Py5', 'Py1', 'Py5'],
        
        ['Py1', 'Py2', 'Py5'],
        ['Py2', 'Py2', 'Py5'],
        ['Py3', 'Py2', 'Py5'],
        ['Py4', 'Py2', 'Py5'],
        ['Py5', 'Py2', 'Py5'],
        
        ['Py1', 'Py3', 'Py5'],
        ['Py2', 'Py3', 'Py5'],
        ['Py3', 'Py3', 'Py5'],
        ['Py4', 'Py3', 'Py5'],
        ['Py5', 'Py3', 'Py5'],
        
        ['Py1', 'Py4', 'Py5'],
        ['Py2', 'Py4', 'Py5'],
        ['Py3', 'Py4', 'Py5'],
        ['Py4', 'Py4', 'Py5'],
        ['Py5', 'Py4', 'Py5'],
        
        ['Py1', 'Py5', 'Py5'],
        ['Py2', 'Py5', 'Py5'],
        ['Py3', 'Py5', 'Py5'],
        ['Py4', 'Py5', 'Py5'],
        ['Py5', 'Py5', 'Py5']]

total = list(range(31,156))

frame = pd.DataFrame(data, columns=['Period1', 'Period2','Period3'])
print(frame)

frame['id'] = total
frame=frame.set_index('id')
print(frame)

frame.to_csv('path_to_file/TransitionsTable.csv')

#%% Check
opened = pd.read_csv('path_to_file/TransitionsTable.csv', index_col='id')
print(opened)
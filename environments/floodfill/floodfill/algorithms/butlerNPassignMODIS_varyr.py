# -*- coding: utf-8 -*-
"""Floodfill algorithm as used in Nogueira et al.

:copyright: 2020, Timo Nogueira Brockmeyer
:license: MIT
"""

import logging

import numpy
import xarray as xr
import matplotlib.pyplot as plt
from collections import defaultdict
import numpy_indexed as npi


def _get_neighbors(x, y, data, distance=1):
    """Helper function for the floodfill algorithm
    to identify neighbors of the focus pixel.

    :param x: x coordinate of the focus pixel
    :type x: int
    :param y: y coordinate of the focus pixel
    :type y: int
    :param data: the raster data
    :type data: numpy.ndarray
    :param distance: the distance for what to consider
        a neighbor, defaults to 1
    :type distance: int, optional
    :return: a boolean array where the neighboring pixels
        of the focus pixel are set to True and all other
        values are False.
    :rtype: numpy.ndarray
    """
    # mask = numpy.zeros_like(data, dtype=numpy.bool) 'np.bool' deprecated, use 'bool' instead - ebutler dec.2023
    mask = numpy.zeros_like(data, dtype=bool)
    y_max, x_max = data.shape
    y_low = max(y - distance, 0)
    y_high = min(y + distance + 1, y_max)
    x_low = max(x - distance, 0)
    x_high = min(x + distance + 1, x_max)
    mask[y_low:y_high, x_low:x_high] = True
    mask[y, x] = False
    return mask



def run(array, cut_off, inputyr):
    """The floodfill agorithm  bsed on the one as described in the paper
    and implemented in Nogueira et al..

    :param array: the dataset
    :type array: xarray.dataset
    :param cut_off: the cut-off value in days –
        this value is a temporal threshold of when to
        consider two fires distinct events.
    :type cut_off: int
    :return: a tuple of length two, containing two numpy.ndarrays
        with the same dimensions as the input 'raster'.
        The first item are the fire patches as connected components
        where each event has a unique id.
        The second item are the burn dates.
    :rtype: tuple
    """
    # rename coordinates
    array = array.rename({'longitude':'x', 'latitude': 'y'})
    
    
    # convert xarray data to numpy
    if inputyr == 2001:
        array = array.rename({'burn_date':'Burn_Date'})
        
    raster1 = array.Burn_Date.to_numpy()
    
    blankburned = xr.ones_like(array)
    blankburned2 = blankburned.rename({'Burn_Date':'burned_area'})
    burned = blankburned2.burned_area.to_numpy()
    
    # empty arrays to assign fireIDs to
    fire_id_total = numpy.zeros_like(raster1, dtype=numpy.int64)
    burn_date_total = numpy.zeros_like(raster1, dtype=numpy.int64)
    fire_size_total = numpy.zeros_like(raster1, dtype=numpy.int64)
    fsx = fire_size_total.copy()
    firesize = numpy.zeros_like(raster1, dtype=numpy.int64)
    #fire_id_total = numpy.full_like(raster1, numpy.nan,dtype=numpy.int64)
    #burn_date_total = numpy.full_like(raster1,numpy.nan, dtype=numpy.int64)
    #fire_size_total = numpy.full_like(raster1, numpy.nan,dtype=numpy.int64)
    #fsx = fire_size_total.copy()
    #firesize = numpy.full_like(raster1,numpy.nan, dtype=numpy.int64)
    fire_counter = 1

    for t in range(0,len(raster1[:,0,0])):
        raster = raster1[t,:,:]
        burn1 = burned[t,:,:]
        # get coordinates of burned pixels
        y_coor, x_coor = numpy.where(raster > 0)
        n_pixels = len(y_coor)
        #print(n_pixels)
        logging.info(f"Found {n_pixels} candidate pixels.")

        # iterate through the pixels
        burn_date_raster = numpy.zeros_like(raster, dtype=numpy.int16)
        fire_id_raster = numpy.zeros_like(raster, dtype=numpy.uint64)
        fire_size_raster = numpy.zeros_like(raster, dtype=numpy.uint64)
        #print(fire_size_raster)
        # fire_counter=1
        for y, x in zip(y_coor, x_coor):
            pixel_date = raster[y, x]
            
            
            #print('date', pixel_date, 'burned_area', burn1[y,x], 'coords', y,x)
            #print(fire_size_raster)
            
            # get pixel neighbors
            neighbor_mask = _get_neighbors(x, y, raster)
            neighbor_ids = fire_id_raster[neighbor_mask]
            neighbor_dates = burn_date_raster[neighbor_mask]

            # meta data of pixel neighbors
            if pixel_date == 1:
                continue
            
                #current_fire = numpy.abs(neighbor_dates - pixel_date) <= pixel_date - 1 # is the fire distinct from the surrounding pixels?
                #print('pixel date', pixel_date, 'coords', y, x)
            if pixel_date == 2:
                current_fire = numpy.abs(neighbor_dates - pixel_date) <= 1 # is the fire distinct from the surrounding pixels?
                #print('pixel date', pixel_date, 'coords', y, x)
            else:
                current_fire = numpy.abs(neighbor_dates - pixel_date) <= cut_off
            old_fire_present = neighbor_ids.sum() > 0
            n_current_fires = current_fire.sum()
            #print('neighbour', neighbor_ids)
            #print('current fire', current_fire)
            #print('indexing',neighbor_ids[current_fire])
            current_ids = numpy.unique(neighbor_ids[current_fire])
            #print('post unique', current_ids)
            n_current_ids = len(current_ids)

    
            # evaluate pixel
            if not old_fire_present or (old_fire_present and n_current_fires == 0):
                # new fire, because there are no previous
                # or only old fires registered in this neighborhood
                if fire_id_raster[y, x] > 0:
                    # an old fire was already here
                    logging.info("An old fire was already present"
                                 f"at pixel ({y},{x}).")
                    continue
                # we actually found a completely new fire
                fire_id_raster[y, x] = fire_counter
                #print('coordinates, y=',y,'x=',x)
                burn_date_raster[y, x] = pixel_date
                bb = burn1[y,x]
                
                fire_size_raster[y,x] = bb
                #print('burn',burn1[y,x])
                #print(bb)
                #print(fire_size_raster[y,x])
                #print(fire_size_raster)
                fire_counter += 1
                continue
    
            if old_fire_present and n_current_fires > 0:
                if n_current_fires == 1 or \
                        (n_current_fires > 1 and n_current_ids == 1):
                    fire_id_raster[y, x] = current_ids[0]
                    burn_date_raster[y, x] = pixel_date
                    indifire = numpy.nansum(burn1[fire_id_raster == current_ids[0]])
                    fire_size_raster[fire_id_raster == current_ids[0]] = indifire
                    #print('indifire1',indifire)
                    continue
                if n_current_fires > 1 and n_current_ids > 1:
                    # find all pixels with these ids
                    which = numpy.isin(fire_id_raster, current_ids)
                    fire_id_raster[which] = current_ids.min()  # assign lowest id
                    fire_id_raster[y, x] = current_ids.min()
                    burn_date_raster[y, x] = pixel_date
                    #print('IDS RASTER')
                    #print(fire_id_raster)
                    #print('SIZE RASTER')
                    #print(fire_size_raster)
                    #print('CURRENT IDS')
                    #print(current_ids.min())
                    #print('fire_size_raster[fire_id_raster == current_ids.min()]')
                    #print(burn1[fire_id_raster == current_ids.min()])
                    indifire = numpy.nansum(burn1[fire_id_raster == current_ids.min()])
                    #print(indifire)
                    #print('indifire2', indifire)
                    fire_size_raster[fire_id_raster == current_ids.min()] = indifire
                    
            
    
    # stitch 'time' layers back together
        fire_id_total[t] = fire_id_raster
        burn_date_total[t] = burn_date_raster
        fire_size_total[t] = fire_size_raster


        
    # TRY USING NUMPY_INDEXED PACKAGE (DIDN'T WORK FOR 2D ARRAY)
    #ids = npi.group_by(fire_id_total)
    #firesize = ids.prod(burned)[1][ids.inverse]
    
    # count through each fire and group samefires
    #for k in range(1, fire_counter):
     #   tt, yy, xx = numpy.where(fire_id_total == k)
      #  individfire = numpy.nansum(burned[tt,yy,xx])
       # firesize[tt,yy,xx] = individfire

    
    # convert back to xarray
    yvals = array.Burn_Date.coords['y'].values
    xvals = array.Burn_Date.coords['x'].values
    tvals = array.Burn_Date.coords['time'].values
    
    outputxr = xr.DataArray(fire_size_total, coords={'time':tvals, 'y':yvals, 'x':xvals}, dims=['time', 'y','x'])
    outputds = outputxr.to_dataset(name='firearea')
    
    
    oxr = xr.DataArray(fire_id_total, coords={'time':tvals, 'y':yvals, 'x':xvals}, dims=['time', 'y','x'])
    ods = oxr.to_dataset(name='fireid')

    return outputds  #, ids, burned, fire_id_total


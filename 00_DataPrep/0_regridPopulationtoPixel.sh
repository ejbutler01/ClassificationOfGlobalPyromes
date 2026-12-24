#!/bin/bash

#SBATCH --mem=300GB

module load gnu12
module load openmpi4
module load cdo

pathpop="path_to_file/PopulationDC_1970-2017.nc"
pixelpoppath="path_to_file/Population_OnPixelGrid"

refgrid=mygrid2

echo $pixelpoppath/Population_1970_2017.nc

module load nco
ncatted -O -a units,x,c,c,"degrees_east" -a units,y,c,c,"degrees_north" $pathpop $pixelpoppath/Population_1970_2017.nc
sleep 10s

cdo -L -remapcon,$refgrid $pixelpoppath/Population_1970_2017.nc $pixelpoppath/Population_1970_2017_PixelGrid.nc

sleep 10s

cdo -L --timestat_date first inttime,1970-01-01,,1year $pixelpoppath/Population_1970_2017_PixelGrid.nc $pixelpoppath/Population_1970_2017_PixelGrid_Interpolated.nc

sleep 10s

ncks -d time,1982-01-01,2017-01-01 $pixelpoppath/Population_1970_2017_PixelGrid_Interpolated.nc $pixelpoppath/Population_1982_2017_PixelGrid_Interpolated.nc


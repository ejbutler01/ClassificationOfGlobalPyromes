#!/bin/bash

#SBATCH --mem=300GB

module load gnu12
module load openmpi4
module load cdo

pathgdp="path_to_file/TotalGDP_1990_2020_30arcsec.nc"
pixelgdppath="path_to_file"

refgrid=mygrid2

echo $pixelgdppath/GDP_1990_2020.nc

module load nco
ncatted -O -a units,x,c,c,"degrees_east" -a units,y,c,c,"degrees_north" $pathgdp $pixelgdppath/GDP_1990_2020.nc
sleep 10s

cdo -L -remapcon,$refgrid $pixelgdppath/GDP_1990_2020.nc $pixelgdppath/GDP_1990_2020_PixelGrid.nc

sleep 10s

cdo -L --timestat_date first inttime,1990-01-01,,1year $pixelgdppath/GDP_1990_2020_PixelGrid.nc $pixelgdppath/GDP_1990_2020_PixelGrid_Interpolated.nc

sleep 10s

ncks -d time,1990-01-01,2018-01-01 $pixelgdppath/GDP_1990_2020_PixelGrid_Interpolated.nc $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated.nc

sleep 10s

cdo -b F32 -timmean $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated.nc $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated_Mean.nc



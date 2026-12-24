#!/bin/bash

#SBATCH --mem=300GB

module load gnu12
module load openmpi4
module load cdo

pixelgdppath="path_to_file"

# Period1
cdo -b F32 -timselmean,4,0,25 $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated.nc $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated_MeanP1.nc

# Period2
cdo -b F32 -timselmean,12,5,12 $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated.nc $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated_MeanP2.nc

# Period3
cdo -b F32 -timselmean,12,17 $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated.nc $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated_MeanP3.nc
#!/bin/bash

#SBATCH --mem=300GB

module load gnu12
module load openmpi4
module load cdo

pixelgdppath="path_to_file"

# Period1
cdo -b F32 -timmean $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated.nc $pixelgdppath/GDP_1990_2018_PixelGrid_Interpolated_Mean.nc

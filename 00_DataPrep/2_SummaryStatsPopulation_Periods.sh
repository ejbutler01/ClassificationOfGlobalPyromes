#!/bin/bash

#SBATCH --job-name POPmeans
#SBATCH -o ./out-%A.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=200GB
#SBATCH --time 14-10:00:00

module load gnu12
module load openmpi4
module load cdo

infile="path_to_file/Population_1982_2017_PixelGrid_Interpolated.nc"
outpath="path_to_file/Population_OnPixelGrid"

cdo timselmean,12,0,24 $infile $outpath/Population_1982_2017_PixelGrid_meanP1.nc

sleep 10s

cdo timselmean,12,13,11 $infile $outpath/Population_1982_2017_PixelGrid_meanP2.nc

sleep 10s

cdo timselmean,11,25 $infile $outpath/Population_1982_2017_PixelGrid_meanP3.nc



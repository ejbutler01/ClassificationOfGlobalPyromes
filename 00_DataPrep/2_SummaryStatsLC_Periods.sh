#!/bin/bash

#SBATCH --job-name LCmeans
#SBATCH -o ./out-%A.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=200GB
#SBATCH --time 14-10:00:00

module load gnu12
module load openmpi4
module load cdo

cdo timselmean,2,0,25 path_to_file/LC_Pixel1992_2018.nc path_to_file/LC_Pixel1992_2018_meanP1.nc

sleep 10s

cdo timselmean,12,3,12 path_to_file/LC_Pixel1992_2018.nc path_to_file/LC_Pixel1992_2018_meanP2.nc

sleep 10s

cdo timselmean,12,15 path_to_file/LC_Pixel1992_2018.nc path_to_file/LC_Pixel1992_2018_meanP3.nc


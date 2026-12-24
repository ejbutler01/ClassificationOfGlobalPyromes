#!/bin/bash

#SBATCH --job-name LCmean
#SBATCH -o ./out-%A.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=200GB
#SBATCH --time 14-10:00:00

module load gnu12
module load openmpi4
module load cdo

cdo timmean path_to_file/LC_Pixel1992_2018.nc path_to_file/LC_Pixel1992_2018_mean.nc



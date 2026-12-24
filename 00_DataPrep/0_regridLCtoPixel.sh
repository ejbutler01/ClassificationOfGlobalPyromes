#!/bin/bash
### Which remapping method to use? https://climatedataguide.ucar.edu/climate-tools/regridding-overview 

#SBATCH --job-name remap
#SBATCH -o ./out-%A.txt
#SBATCH -p big
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=400GB
#SBATCH --time 14-10:00:00

module load gnu12
module load openmpi4
module load cdo

for y in {1993..2018}; do

cdo -L -remapbil,mygrid 'path_to_file/ESACCI-LC-L4-PFT-Map-300m-P1Y-'$y'-v2.0.8.nc' 'path_to_file/LC_'$y'.nc'

done
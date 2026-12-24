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

cdo timmean $infile $outpath/Population_1982_2017_PixelGrid_Mean.nc





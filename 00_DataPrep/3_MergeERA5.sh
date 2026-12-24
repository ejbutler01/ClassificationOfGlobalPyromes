#!/bin/bash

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

# merge t2m files, and convert units K to C
cdo -b F32 -addc,-273.15 -mergetime path_to_file/t2m_*.nc path_to_file/t2m_Pixel1982_2018.nc

sleep 10s

# merge tp files, and convert units m/day to mm/month
#cdo -b F32 -mulc,1000 -muldpm -mergetime path_to_file/tp_*.nc path_to_file/tp_Pixel1982_2018.nc


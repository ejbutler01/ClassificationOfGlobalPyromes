#!/bin/bash

#SBATCH --job-name modis
#SBATCH -o ./out-%A.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=300GB
#SBATCH --time 14-10:00:00

module load gnu12
module load openmpi4
module load cdo

yrlist=(2019 2020)

for y in "${yrlist[@]}"; do

infile='path_to_file/Burn_Date.86400.43200.'$y'.nc'
inoutfile='path_to_file/BA_TEST1_'$y'.nc'
outfile='path_to_file/BA_New_'$y'.nc'

reffile=mygrid

echo $infile
echo $outfile

%cdo -remapbil,$reffile [ -expr,'Burn_Date = ((Burn_Date > 0)) ? Burn_Date : 0.25' $infile ] $outfile
%cdo -remapsum,$reffile [ -expr,'Burn_Date = (Burn_Date > 0) ? 0.25 : Burn_Date' $infile ] $outfile

cdo -expr,'Burn_Date = (Burn_Date > 0) ? 0.25 : Burn_Date' $infile $inoutfile
cdo -L -remapsum,$reffile $inoutfile $outfile

%cdo -expr,'burn_date = (burn_date > 0) ? 0.25 : burn_date' $infile $inoutfile
%cdo -L -remapsum,$reffile $inoutfile $outfile

done



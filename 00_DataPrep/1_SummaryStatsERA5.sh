#!/bin/bash

#SBATCH --job-name StatsE5
#SBATCH -o ./out-%A.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=200GB
#SBATCH --time 14-10:00:00

module load gnu12
module load openmpi4
module load cdo

tp_infile="path_to_file/tp_Pixel1982_2018.nc"
t2m_infile="path_to_file/t2m_Pixel1982_2018.nc"

tp_outpath="path_to_file"
t2m_outpath="path_to_file"

#cdo -b F32 -chname,tp,tpsum -timmean -yearsum $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualSum.nc
#cdo -b F32 -timmean -yearmin $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMinMonth.nc
#cdo -b F32 -timmean -yearmax $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMaxMonth.nc
#cdo -b F32 -ymonmean $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanSeasonalCycle.nc

#cdo -b F32 -timmean -yearmin $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMinMonth.nc
#cdo -b F32 -chname,t2m,t2mmax -timmean -yearmax $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMaxMonth.nc
cdo -b F32 -chname,t2m,t2mmean -timmean $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMean.nc
#cdo -b F32 -ymonmean $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanSeasonalCycle.nc




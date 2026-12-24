#!/bin/bash

#SBATCH --job-name StatsE5
#SBATCH -o ./out-%A.txt
#SBATCH -p big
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

# Period 1

#cdo -b F32 -chname,tp,tpsum -timselmean,12,0,25 -yearsum $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualSumP1.nc
#cdo -b F32 -timselmean,12,0,25 -yearmin $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMinMonthP1.nc
#cdo -b F32 -timselmean,12,0,25 -yearmax $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMaxMonthP1.nc

#cdo -b F32 -timselmean,12,0,25 -yearmin $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMinMonthP1.nc
#cdo -b F32 -chname,t2m,t2mmax -timselmean,12,0,25 -yearmax $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMaxMonthP1.nc
cdo -b F32 -chname,t2m,t2mmean -timselmean,12,0,25 -yearmean $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMeanP1.nc


# Period 2

#cdo -b F32 -chname,tp,tpsum -timselmean,12,13,12 -yearsum $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualSumP2.nc
#cdo -b F32 -timselmean,12,13,12 -yearmin $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMinMonthP2.nc
#cdo -b F32 -timselmean,12,13,12 -yearmax $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMaxMonthP2.nc

#cdo -b F32 -timselmean,12,13,12 -yearmin $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMinMonthP2.nc
#cdo -b F32 -chname,t2m,t2mmax -timselmean,12,13,12 -yearmax $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMaxMonthP2.nc
cdo -b F32 -chname,t2m,t2mmean -timselmean,12,13,12 -yearmean $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMeanP2.nc


# Period 3

#cdo -b F32 -chname,tp,tpsum -timselmean,12,25 -yearsum $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualSumP3.nc
#cdo -b F32 -timselmean,12,25 -yearmin $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMinMonthP3.nc
#cdo -b F32 -timselmean,12,25 -yearmax $tp_infile $tp_outpath/tp_Pixel1982_2018_MeanAnnualMaxMonthP3.nc

#cdo -b F32 -timselmean,12,25 -yearmin $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMinMonthP3.nc
#cdo -b F32 -chname,t2m,t2mmax -timselmean,12,25 -yearmax $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMaxMonthP3.nc
cdo -b F32 -chname,t2m,t2mmean -timselmean,12,25 -yearmean $t2m_infile $t2m_outpath/t2m_Pixel1982_2018_MeanAnnualMeanP3.nc

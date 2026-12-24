#!/bin/bash

#SBATCH --mem=300GB

module load gnu12
module load openmpi4
module load cdo

infileGDP="path_to_file/GDP_1990_2018_PixelGrid_Interpolated_Mean.nc"
infilePop="path_to_file/Population_1982_2017_PixelGrid_Mean.nc"
infileLC="path_to_file/LC_Pixel1992_2018_mean.nc"

infileTPsum="path_to_file/tp_Pixel1982_2018_MeanAnnualSum.nc"
infileT2Mmean="path_to_file/t2m_Pixel1982_2018_MeanAnnualMean.nc"
infileT2Mmax="path_to_file/t2m_Pixel1982_2018_MeanAnnualMaxMonth.nc"

infileFWImean="path_to_file/FWI_1982_2018_PixelMean.nc"
infileFWImax="path_to_file/FWI_1982_2018_PixelMeanYearMax.nc"
infileFWImmm="path_to_file/FWI_1982_2018_PixelMeanYearMonMaxMean.nc"

outfileERA5="path_to_file/ERA5_FactorsLogReg_Alltime2D.nc"
outfile="path_to_file/FactorsLogReg_Alltime2D.nc"

#cdo -O -chname,tp,tpsum $infileTPsum $infileTPsum
#cdo -O -chname,t2m,t2mmean $infileT2Mmean $infileT2Mmean
#cdo -O -chname,t2m,t2mmax $infileT2Mmax $infileT2Mmax

sleep 10s

cdo merge $infileTPsum $infileT2Mmean $infileT2Mmax $infileFWImean $infileFWImax $infileFWImmm $outfileERA5

sleep 10s

cdo merge $infileGDP $infilePop $infileLC $outfileERA5 $outfile

sleep 10s
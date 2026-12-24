#!/bin/bash

#SBATCH -p big
#SBATCH --mem=300GB

module load gnu12
module load openmpi4
module load cdo

#### PERIOD 1

infileGDPp1="path_to_file/GDP_1990_2018_PixelGrid_Interpolated_MeanP1.nc"
infilePopp1="path_to_file/Population_1982_2017_PixelGrid_meanP1.nc"
infileLCp1="path_to_file/LC_Pixel1992_2018_meanP1.nc"

infileTPsump1="path_to_file/tp_Pixel1982_2018_MeanAnnualSumP1.nc"
infileT2Mmeanp1="path_to_file/t2m_Pixel1982_2018_MeanAnnualMeanP1.nc"
infileT2Mmaxp1="path_to_file/t2m_Pixel1982_2018_MeanAnnualMaxMonthP1.nc"

infileFWImeanp1="path_to_file/FWI_1982_2018_PixelMeanP1.nc"
infileFWImaxp1="path_to_file/FWI_1982_2018_PixelMeanYearMaxP1.nc"
infileFWImmmp1="path_to_file/FWI_1982_2018_PixelMeanYearMonMaxMeanP1.nc"

outfileERA5p1="path_to_file/ERA5_FactorsLogReg_Alltime2D_Period1.nc"
outfilep1="path_to_file/FactorsLogReg_Alltime2D_Period1.nc"

sleep 10s

cdo merge $infileTPsump1 $infileT2Mmeanp1 $infileT2Mmaxp1 $infileFWImeanp1 $infileFWImaxp1 $infileFWImmmp1 $outfileERA5p1

sleep 10s

cdo merge $infileGDPp1 $infilePopp1 $infileLCp1 $outfileERA5p1 $outfilep1

sleep 10s


#### PERIOD 2

infileGDPp2="path_to_file/GDP_1990_2018_PixelGrid_Interpolated_MeanP2.nc"
infilePopp2="path_to_file/Population_1982_2017_PixelGrid_meanP2.nc"
infileLCp2="path_to_file/LC_Pixel1992_2018_meanP2.nc"

infileTPsump2="path_to_file/tp_Pixel1982_2018_MeanAnnualSumP2.nc"
infileT2Mmeanp2="path_to_file/t2m_Pixel1982_2018_MeanAnnualMeanP2.nc"
infileT2Mmaxp2="path_to_file/t2m_Pixel1982_2018_MeanAnnualMaxMonthP2.nc"

infileFWImeanp2="path_to_file/FWI_1982_2018_PixelMeanP2.nc"
infileFWImaxp2="path_to_file/FWI_1982_2018_PixelMeanYearMaxP2.nc"
infileFWImmmp2="path_to_file/FWI_1982_2018_PixelMeanYearMonMaxMeanP2.nc"

outfileERA5p2="path_to_file/ERA5_FactorsLogReg_Alltime2D_Period2.nc"
outfilep2="path_to_file/FactorsLogReg_Alltime2D_Period2.nc"

sleep 10s

cdo merge $infileTPsump2 $infileT2Mmeanp2 $infileT2Mmaxp2 $infileFWImeanp2 $infileFWImaxp2 $infileFWImmmp2 $outfileERA5p2

sleep 10s

cdo merge $infileGDPp2 $infilePopp2 $infileLCp2 $outfileERA5p2 $outfilep2

sleep 10s


#### PERIOD 3

infileGDPp3="path_to_file/GDP_1990_2018_PixelGrid_Interpolated_MeanP3.nc"
infilePopp3="path_to_file/Population_1982_2017_PixelGrid_meanP3.nc"
infileLCp3="path_to_file/LC_Pixel1992_2018_meanP3.nc"

infileTPsump3="path_to_file/tp_Pixel1982_2018_MeanAnnualSumP3.nc"
infileT2Mmeanp3="path_to_file/t2m_Pixel1982_2018_MeanAnnualMeanP3.nc"
infileT2Mmaxp3="path_to_file/t2m_Pixel1982_2018_MeanAnnualMaxMonthP3.nc"

infileFWImeanp3="path_to_file/FWI_1982_2018_PixelMeanP3.nc"
infileFWImaxp3="path_to_file/FWI_1982_2018_PixelMeanYearMaxP3.nc"
infileFWImmmp3="path_to_file/FWI_1982_2018_PixelMeanYearMonMaxMeanP3.nc"

outfileERA5p3="path_to_file/ERA5_FactorsLogReg_Alltime2D_Period3.nc"
outfilep3="path_to_file/FactorsLogReg_Alltime2D_Period3.nc"

sleep 10s

cdo merge $infileTPsump3 $infileT2Mmeanp3 $infileT2Mmaxp3 $infileFWImeanp3 $infileFWImaxp3 $infileFWImmmp3 $outfileERA5p3

sleep 10s

cdo merge $infileGDPp3 $infilePopp3 $infileLCp3 $outfileERA5p3 $outfilep3

sleep 10s
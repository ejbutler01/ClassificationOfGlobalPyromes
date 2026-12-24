#!/bin/bash

#SBATCH --mem=250GB

module load gnu12
module load openmpi4
module load cdo

outfolder="path_to_file"

# Period 1
sleep 10s

cdo -L -b F32 -chname,fwinx,fwimean -timselmean,12,0,25 -yearmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanP1.nc

#cdo -L -b F32 -chname,fwinx,fwimax -timselmean,12,0,25 -yearmax $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMaxP1.nc

#cdo -b F32 -chname,fwinx,fwimmm -timselmean,12,0,25 -yearmax -monmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMonMaxMeanP1.nc


# Period 2
sleep 10s

cdo -L -b F32 -chname,fwinx,fwimean -timselmean,12,13,12 -yearmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanP2.nc

#cdo -L -b F32 -chname,fwinx,fwimax -timselmean,12,13,12 -yearmax $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMaxP2.nc

#cdo -b F32 -chname,fwinx,fwimmm -timselmean,12,13,12 -yearmax -monmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMonMaxMeanP2.nc


# Period 3
sleep 10s

cdo -L -b F32 -chname,fwinx,fwimean -timselmean,12,25 -yearmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanP3.nc

#cdo -L -b F32 -chname,fwinx,fwimax -timselmean,12,25 -yearmax $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMaxP3.nc

#cdo -L -b F32 -chname,fwinx,fwimmm -timselmean,12,25 -yearmax -monmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMonMaxMeanP3.nc
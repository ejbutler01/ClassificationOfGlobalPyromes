#!/bin/bash

#SBATCH --mem=250GB

module load gnu12
module load openmpi4
module load cdo

outfolder="path_to_file"

sleep 10s

cdo -L -b F32 -chname,fwinx,fwimean -timmean -yearmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMean.nc

#cdo -L -b F32 -chname,fwinx,fwimax -timmean -yearmax $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMax.nc

#cdo -b F32 -chname,fwinx,fwimmm -timmean -yearmax -monmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMonMaxMean.nc

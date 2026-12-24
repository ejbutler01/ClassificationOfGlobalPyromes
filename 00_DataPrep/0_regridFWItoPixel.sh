#!/bin/bash

#SBATCH --mem=200GB

module load gnu12
module load openmpi4
module load cdo

infile="path_to_file/FireWeatherIndex_1980-2019.nc"
outfolder="path_to_file"

refgrid=mygrid2

module load nco

ncks -d time,1982-01-01,2018-12-31 $infile $outfolder/FWI_1982_2018_daily.nc

sleep 10s

cdo -remapbil,$refgrid $outfolder/FWI_1982_2018_daily.nc $outfolder/FWI_1982_2018_dailyPixel.nc

sleep 10s

cdo -chname,fwinx,fwimean -timmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMean.nc

sleep 10s

cdo -chname,fwinx,fwimax -timmean -yearmax $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMax.nc

sleep 10s

cdo -chname,fwinx,fwimmm -timmean -yearmax -monmean $outfolder/FWI_1982_2018_dailyPixel.nc $outfolder/FWI_1982_2018_PixelMeanYearMonMaxMean.nc

sleep 10s


#!/bin/bash
### Which remapping method to use? https://climatedataguide.ucar.edu/climate-tools/regridding-overview 

path_out='path_to_file'

file_ref=mygrid2
method=$1

for y in {1982..2018}; do

# landcover
filename='path_to_file/tp.monthly.era5_land.'$y'.nc'
echo $filename
sbatch --job-name=remap_${f} --exclusive=user --mem=250GB --time=08:00:00 --output="out_${f}_%A.%a.out" --error="out_${f}_%A.%a.err" remap_raster_script.sh ${filename} ${file_ref} ${path_out}tp/tp_${y}.nc ${method} ${y}

done

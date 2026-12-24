#!/bin/bash

file_remap=$1
file_ref=$2
file_out=$3
method=$4
year=$5

echo $year

module load gnu12
module load openmpi4
module load cdo

case $method in
   bilinear)
   cdo -L -remapbil,${file_ref} $file_remap $file_out
   ;;
   con)
   cdo -L remapcon,${file_ref} $file_remap $file_out
   ;;
esac


#!/bin/bash
#SBATCH --job-name floodfill
#SBATCH -o ./test-%A.txt
#SBATCH --ntasks=12
#SBATCH --cpus-per-task=16
#SBATCH --mem=250GB
#SBATCH --time=10-10:00:00


source /Net/Groups/BGI/people/ebutler/miniconda3/bin/activate py38

echo $1
python path_to_file/0_FloodfillFireSizes.py $1



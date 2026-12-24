#!/bin/bash

#SBATCH --array=237-522%10
#SBATCH --job-name="MODIS_FireSize"
#SBATCH --partition=work
#SBATCH --mem=250GB
#SBATCH --time=30-12:00:00
#SBATCH --output="./out_outputs/out_%a.txt"
#SBATCH --error="./error_outputs/error_%a.txt"
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1

source path_to_conda_env/miniconda3/bin/activate py38
echo $SLURM_ARRAY_TASK_ID
conda activate py38
python path_to_script/FloodfillMODISrunAUTO.py $SLURM_ARRAY_TASK_ID
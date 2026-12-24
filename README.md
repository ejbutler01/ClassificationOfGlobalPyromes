# Classification of global pyromes between 1982 and 2018 reveals polarisation of fire regimes
This is the repository for the paper:\
   _Classification of global pyromes between 1982 and 2018 reveals polarisation of fire regimes._\
   E. Butler, S. Sippel and A. Bastos (2026)\
   https://doi.org/10.1016/j.pyro.2026.100030\

## Data Availability
All input datasets are publicly available:
+ Burned area data FireCCILT11 is available at https://doi.org/10.5285/b1bd715112ca43ab948226d11d72b85e
+ Burned area data MODIS MCD64A1 is available at https://doi.org/10.5067/MODIS/MCD64A1.061. 
+ GFED regional map is available at https://www.globalfiredata.org/data.html.
+ ERA5-Land reanalysis is available through the Copernicus Climate Datastore at https://doi.org/10.24381/cds.68d2bb30. 
+ Fire Weather Index (FWI) data is available through the Copernicus Emergency Management Service at https://doi.org/10.24381/cds.0e89c522.
+ ESA Land Cover CCI is available at https://maps.elie.ucl.ac.be/CCI/viewer/download.php. 
+ HYDE 3.2 dataset is available at https://doi.org/10.24416/UU01-XUTQN5. 
+ GDP data is available at https://doi.org/10.5281/zenodo.13943886. 

All links above last accessed 21 December 2026.

## Setup and Requirements
The `.sh` files are designed to be used in a SLURM environment. These require `openmpi4`, `gnu12`, `hdf5`, `cdo`, and `nco`.\
There are 2 separate python environments for different parts of the code. `floodfill` scripts must be run in environment `py38`. \
All else must be run in environment `py311` which can be set up using the environment file `./environments/py311.yml`
### `py38`
The python environment `py38` can be set up using the environment file `./environments/py38.yml`.\
The folder `./environments/floodfill/` must also be downloaded and can be added to the `py38` environment using `setup.py`

## Reproducibility
After following the setup instructions, the numbered workflow can be executed. \
Numbered files/folders must be run in order. \
All numbered files in a folder must be run before any in the next sequential folder. \
Un-numbered 'Figure' scripts can be run in any order after the numbered sequential files in their folder.

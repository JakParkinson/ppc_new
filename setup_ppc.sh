source ~/.bashrc
conda activate myenv

# Load required modules
module load astro
module load cuda/12.4

# Change to working directory
cd ~/ppc_new/gpu

# Set environment variables
export PPCTABLESDIR=../ice/spice_ftp-v3m/
export NEXTGENDIR=../upgrade_files/upgrade/
export FWID=0.5
#export WFLA=$WAVELENGTH  # Use the wavelength parameter
export FLDR=0
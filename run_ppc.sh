#!/bin/bash
#SBATCH --job-name=ppc_gpu        # Job name
#SBATCH --output=ppc_%j.out       # Standard output
#SBATCH --error=ppc_%j.err        # Error log
#SBATCH --partition=icecube_gpu   # Use GPU partition
#SBATCH --gres=gpu:1              # Request 1 GPU
#SBATCH --ntasks=1                # Single task
#SBATCH --cpus-per-task=1         # One CPU core
#SBATCH --time=02:30:00           # Time limit
#SBATCH --mem=10G                 # Memory request

# Get parameters from command line (with defaults)
ANGLE="${1:-0}"
NUM_EVENTS="${2:-100000}"
WAVELENGTH="${3:-450}"  # Now we'll pass wavelength as parameter

echo "Starting job with:"
echo "Angle: $ANGLE"
echo "Events: $NUM_EVENTS"
echo "Wavelength: $WAVELENGTH"

# Activate conda environment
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
export WFLA=$WAVELENGTH  # Use the wavelength parameter
export FLDR=$ANGLE

# Run PPC
echo "Running PPC with angle: $ANGLE, wavelength: $WAVELENGTH"
./ppc 1 1 $NUM_EVENTS 0 > "../output_hits_complete_flash_regdom_2_narrow/output_${ANGLE}deg_${WAVELENGTH}nm.txt"

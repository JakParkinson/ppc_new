#!/bin/bash
#SBATCH --job-name=f2k_ppc        
#SBATCH --output=f2k_%j.out       
#SBATCH --error=f2k_%j.err        
#SBATCH --partition=icecube_gpu   
#SBATCH --gres=gpu:1              
#SBATCH --ntasks=1                
#SBATCH --cpus-per-task=1         
#SBATCH --time=02:30:00           
#SBATCH --mem=10G                 

# Event parameters
X="-250.00"
Y="-521.00"
Z="498.50"
ENERGY="1e2"        # Energy in GeV
ZENITH="0"         # Zenith angle in degrees
AZIMUTH="0"         # Azimuth angle in degrees


# Environment setup
source ~/.bashrc
conda activate myenv
module load astro
module load cuda/12.4

# Change to working directory
cd ~/ppc_new/gpu

# Set environment variables
export PPCTABLESDIR=../ice/spice_ftp-v3m/
export NEXTGENDIR=../upgrade_files/upgrade/

# Create f2k input
cat > cascade.f2k << EOF
V 2000.1.2
TBEGIN ? ? ?
EM 0 1 0 0 0 0
MC E ${ENERGY} x ${X} y ${Y} z ${Z} theta ${ZENITH} phi ${AZIMUTH}
TR 0 0 e ${X} ${Y} ${Z} ${ZENITH} ${AZIMUTH} 0 ${ENERGY} 0
EE
TEND ? ? ?
END
EOF

# Run PPC
echo "Running PPC with single cascade at coordinates (${X}, ${Y}, ${Z})"
cat cascade.f2k | ./ppc 0 > "../output_hits_automated_reg_default_wv/cascade_${ENERGY}GeV.txt"

# Clean up
rm cascade.f2k
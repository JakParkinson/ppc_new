#!/bin/bash
#SBATCH --job-name=f2k_mult        
#SBATCH --output=f2k_mult_%j.out       
#SBATCH --error=f2k_mult_%j.err        
#SBATCH --partition=icecube_gpu   
#SBATCH --gres=gpu:1              
#SBATCH --ntasks=1                
#SBATCH --cpus-per-task=1         
#SBATCH --time=02:30:00           
#SBATCH --mem=10G                 

# DOM position
X_CENTER="-251.0"
Y_CENTER="-521.0"
Z_CENTER="496.07"
N_EVENTS="10"    # Number of events to generate

# Environment setup
source ~/.bashrc
conda activate myenv
module load astro
module load cuda/12.4

cd ~/ppc_new/gpu

export PPCTABLESDIR=../ice/spice_ftp-v3m/
export NEXTGENDIR=../upgrade_files/upgrade/

cat > generate_events.py << EOF
import numpy as np
import sys

# DOM center position
x_center = float("${X_CENTER}")
y_center = float("${Y_CENTER}")
z_center = float("${Z_CENTER}")
n_events = int("${N_EVENTS}")

# Muon parameters
energy = 100.9  # GeV
x_offset = 6.0  # meters

# Fixed muon position (6m in +x direction from center)
x = x_center + x_offset
y = y_center
z = z_center

# Fixed angles for muon moving towards DOM
zenith_deg = 90.0  # horizontal motion
azimuth_deg = 0.0  # moving in -x direction

# header
print("V 2000.1.2")
print("TBEGIN ? ? ?")

# Generate multiple events with same configuration
for i in range(n_events):
    print("EM 0 1 0 0 0 0")
    print(f"MC E {energy} x {x} y {y} z {z} theta {zenith_deg} phi {azimuth_deg}")
    print(f"TR 0 0 amu {x} y {y} z {z} {zenith_deg} {azimuth_deg} 0 {energy} 0")
    print("EE")

print("TEND ? ? ?")
print("END")
EOF

# Run PPC
python generate_events.py | ./ppc 0 > "../output_hits_automated_reg_default_wv/muon_fixed_position_${N_EVENTS}.txt"

# Clean up
rm generate_events.py
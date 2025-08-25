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

# position of dom:
X_CENTER="-251.0"
Y_CENTER="-521.0"
Z_CENTER="496.07"
RADIUS="0.55"      # .55 meter radius
ENERGY="10.0"      # 1 GeV
N_EVENTS="100000"    # Number of events to generate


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

# if specified, otherwise defaults
x_center = float("${X_CENTER}")
y_center = float("${Y_CENTER}")
z_center = float("${Z_CENTER}")
radius = float("${RADIUS}")
energy = float("${ENERGY}")
n_events = int("${N_EVENTS}")


# header, dont know if its necessary?
print("V 2000.1.2")
print("TBEGIN ? ? ?")


for i in range(n_events):
    # Position angles
    phi_pos = np.random.uniform(0, 2*np.pi)
    costheta_pos = np.random.uniform(-1, 1)
    theta_pos = np.arccos(costheta_pos)
    
    # position changes
    dx = radius * np.sin(theta_pos) * np.cos(phi_pos)
    dy = radius * np.sin(theta_pos) * np.sin(phi_pos)
    dz = radius * np.cos(theta_pos)
    
    # new position
    x = x_center + dx
    y = y_center + dy
    z = z_center + dz
    
    # Direction angles (different from position angles)
    phi_dir = np.random.uniform(0, 2*np.pi)
    costheta_dir = np.random.uniform(-1, 1)
    theta_dir = np.arccos(costheta_dir)
    
    # Convert to degrees for TR line
    theta_deg = theta_dir * 180/np.pi
    phi_deg = phi_dir * 180/np.pi
    
    # event with random direction angles
    print("EM 0 1 0 0 0 0")
    print(f"MC E {energy} x {x} y {y} z {z} theta {theta_deg} phi {phi_deg}")
    print(f"TR 0 0 hadr {x} {y} {z} {theta_deg} {phi_deg} 0 {energy} 0")
    print("EE")

print("TEND ? ? ?")
print("END")
EOF

python generate_events.py | ./ppc 0 > "../output_hits_automated_reg_default_wv/sphere_degg_100000.txt"

rm generate_events.py
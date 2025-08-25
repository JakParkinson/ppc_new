#!/bin/bash
#SBATCH --job-name=ppc_gpu        
#SBATCH --output=f2k_mult_%j.out       
#SBATCH --error=f2k_mult_%j.err        
#SBATCH --partition=icecube_gpu   
#SBATCH --gres=gpu:1              
#SBATCH --ntasks=1                
#SBATCH --cpus-per-task=1         
#SBATCH --time=02:30:00           
#SBATCH --mem=10G                 

# Central position
X_CENTER="-251.0"
Y_CENTER="-521.0"
Z_CENTER="498.07"
RADIUS="5.0"      # 5 meter radius
ENERGY="1.0"      # 1 GeV
N_EVENTS="1"    # Number of events to generate


# Environment setup
source ~/.bashrc
conda activate myenv
module load astro
module load cuda/12.4

cd ~/ppc_new/gpu

export PPCTABLESDIR=../ice/spice_ftp-v3m/
export NEXTGENDIR=../upgrade_files/upgrade/


# Create f2k input with random positions on sphere
cat > cascade.f2k << 'EOF'
V 2000.1.2
TBEGIN ? ? ?
EOF

# Generate N_EVENTS random positions on sphere
awk -v n=$N_EVENTS -v x=$X_CENTER -v y=$Y_CENTER -v z=$Z_CENTER -v r=$RADIUS -v e=$ENERGY '
BEGIN {
    srand();
    for(i=0; i<n; i++) {
        # Random angles for position calculation only
        phi = rand() * 2 * 3.14159265359;  # Random azimuth [0, 2π]
        costheta = 2 * rand() - 1;         # Random cos(theta) [-1, 1]
        theta = acos(costheta);            # Convert to theta
        
        # Convert to cartesian coordinates on sphere
        dx = r * sin(theta) * cos(phi);
        dy = r * sin(theta) * sin(phi);
        dz = r * costheta;
        
        # Add to center position
        newx = x + dx;
        newy = y + dy;
        newz = z + dz;
        
        # Write event - note theta/phi set to 0 since cascade is isotropic
        print "EM 0 1 0 0 0 0";
        printf("MC E %f x %f y %f z %f theta 0 phi 0\n", e, newx, newy, newz);
        printf("TR 0 0 hadr %f %f %f 0 0 0 %f 0\n", newx, newy, newz, e);
        print "EE";
    }
    
    print "TEND ? ? ?";
    print "END";
}' >> cascade.f2k

# Run PPC
cat cascade.f2k | ./ppc 0 > "../output_hits_automated_reg_default_wv/sphere_cascades_r${RADIUS}m_${ENERGY}GeV.txt"

# Clean up
rm cascade.f2k
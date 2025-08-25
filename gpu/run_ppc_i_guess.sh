#!/bin/bash
#SBATCH --job-name=ppc        
#SBATCH --output=ppc%j.out      
#SBATCH --error=ppc%j.err        
#SBATCH --partition=icecube_gpu   
#SBATCH --gres=gpu:1              
#SBATCH --ntasks=1                
#SBATCH --cpus-per-task=1         
#SBATCH --time=02:30:00           
#SBATCH --mem=10G                 

# position of dom:


source ~/.bashrc
conda activate myenv
module load astro
module load cuda/12.4

cd ~/ppc_new/gpu

export PPCTABLESDIR=../ice/spice_bfr-v2/
export NEXTGENDIR=../upgrade_files/upgrade/

NUM_EVENTS=100000
> out_muon.txt 
# Loop through and run the AWK script NUM_EVENTS times
for ((event_num = 1; event_num <= NUM_EVENTS; event_num++)); do
    # Run the AWK script and append the output to a file (out_muon_<event_num>.txt)
    ./muon_vert.awk | ./ppc 0 >> "out_muon_100000.txt"
done


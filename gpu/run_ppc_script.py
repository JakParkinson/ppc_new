# Option 1: run_ppc.py
import os
import subprocess

def run_ppc(fldr=0, wfla=450, n_photons=100000, output_file="out_file.txt"):
    # Set environment variables
    env = os.environ.copy()
    env['PPCTABLESDIR'] = '../ice/spice_ftp-v3m/'
    env['WFLA'] = str(wfla)
    env['FLDR'] = str(fldr)
    
    # Construct PPC command
    command = f"./ppc 1 1 {n_photons} 0"
    
    try:
        # Run PPC and redirect output
        with open(output_file, 'w') as f:
            result = subprocess.run(command.split(), 
                                 env=env,
                                 stdout=f,
                                 stderr=subprocess.PIPE,
                                 text=True)
        
        if result.returncode == 0:
            print(f"Successfully ran PPC with:")
            print(f"- FLDR: {fldr}")
            print(f"- WFLA: {wfla}")
            print(f"- Photons: {n_photons}")
            print(f"Output saved to: {output_file}")
        else:
            print(f"Error running PPC: {result.stderr}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='Run PPC with specified parameters')
    parser.add_argument('--fldr', type=float, default=0, help='Flasher direction')
    parser.add_argument('--wfla', type=int, default=450, help='Wavelength')
    parser.add_argument('--photons', type=int, default=100000, help='Number of photons')
    parser.add_argument('--output', type=str, default='out_file.txt', help='Output file')
    
    args = parser.parse_args()
    run_ppc(args.fldr, args.wfla, args.photons, args.output)

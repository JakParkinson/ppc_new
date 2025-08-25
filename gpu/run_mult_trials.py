import subprocess
import os
import argparse

def run_multiple_trials(n_trials=100, photons_per_trial=1000, output_dir="flasher_trials"):
    # Create output directory if it doesn't exist
    print("test")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Main output file that will contain all trials
    main_output = os.path.join(output_dir, "all_trials_mdom_left_0_changed_conf_and_effective_area.txt")
    
    print("starting")
    with open(main_output, 'w') as outfile:
        for trial in range(n_trials):
            print("on trial", trial)
            # Run PPC command
            command = f"./ppc 1 1 {photons_per_trial} 0"
            try:
                # Run the command and capture output
                result = subprocess.run(command.split(), 
                                     capture_output=True, 
                                     text=True)
                
                # Add trial number to each line of output
                for line in result.stdout.split('\n'):
                    if line.startswith('HIT'):
                        # Add trial number at the end of each hit line
                        outfile.write(f"{line} TRIAL={trial}\n")
                
                # Print progress
                if (trial + 1) % 100 == 0:
                    print(f"Completed {trial + 1}/{n_trials} trials")
                    
            except subprocess.CalledProcessError as e:
                print(f"Error in trial {trial}: {e}")
                continue

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run multiple PPC flasher trials')
    parser.add_argument('--n_trials', type=int, default=10000,
                      help='Number of trials to run')
    parser.add_argument('--photons', type=int, default=10000,
                      help='Number of photons per trial')
    parser.add_argument('--output_dir', type=str, default="flasher_trials",
                      help='Output directory for trial data')
    
    args = parser.parse_args()
    run_multiple_trials(args.n_trials, args.photons, args.output_dir)

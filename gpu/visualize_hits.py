import subprocess
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Set backend to non-interactive
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def run_ppc_and_get_hits(string, dom, n_photons, device=0):
    cmd = f"./ppc {string} {dom} {n_photons} {device}"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    hits = []
    
    for line in result.stdout.split('\n'):
        if line.startswith('HIT'):
            parts = line.split()
            hits.append({
                'string': int(parts[1]),
                'om': int(parts[2].split('_')[0]),
                'time': float(parts[3]),
                'wavelength': float(parts[4]),
                'p_theta': float(parts[5]),
                'p_phi': float(parts[6]),
                'd_theta': float(parts[7]),
                'd_phi': float(parts[8])
            })
    
    return pd.DataFrame(hits)

def load_geometry():
    df = pd.read_csv('/groups/icecube/jackp/ppc_new/ice/spice_ftp-v3m/geometry.csv')
    return df

def save_visualizations(hits_df, geo_df, string, dom):
    # 1. Time distribution
    plt.figure(figsize=(10, 6))
    plt.hist(hits_df['time'], bins=30, color='blue', alpha=0.6)
    plt.xlabel('Time (ns)')
    plt.ylabel('Number of Hits')
    plt.title(f'Hit Time Distribution - String {string}, DOM {dom}')
    plt.savefig('time_distribution.png')
    plt.close()

    # 2. Spatial distribution
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    # All DOMs
    ax.scatter(geo_df['x'], geo_df['y'], geo_df['z'], 
              c='gray', alpha=0.1, s=1, label='All DOMs')
    
    # Hit DOMs
    for _, hit in hits_df.iterrows():
        hit_pos = geo_df[(geo_df['string'] == hit['string']) & 
                         (geo_df['om'] == hit['om'])]
        if not hit_pos.empty:
            ax.scatter(hit_pos['x'], hit_pos['y'], hit_pos['z'], 
                      c='red', s=50, alpha=0.6)
    
    # Flasher DOM
    flasher_pos = geo_df[(geo_df['string'] == string) & (geo_df['om'] == dom)]
    if not flasher_pos.empty:
        ax.scatter(flasher_pos['x'], flasher_pos['y'], flasher_pos['z'], 
                  c='green', s=100, label='Flasher DOM')
    
    ax.set_xlabel('X (m)')
    ax.set_ylabel('Y (m)')
    ax.set_zlabel('Z (m)')
    ax.set_title(f'Spatial Distribution of Hits - String {string}, DOM {dom}')
    plt.legend()
    plt.savefig('spatial_distribution.png')
    plt.close()

    # 3. Angular distribution
    plt.figure(figsize=(10, 10))
    ax = plt.subplot(111, projection='polar')
    scatter = ax.scatter(hits_df['p_phi'], hits_df['p_theta'], 
                        c=hits_df['time'], cmap='viridis', alpha=0.6)
    plt.colorbar(scatter, label='Time (ns)')
    plt.title(f'Angular Distribution of Hits - String {string}, DOM {dom}')
    plt.savefig('angular_distribution.png')
    plt.close()

    print("Saved visualization plots:")
    print("- time_distribution.png")
    print("- spatial_distribution.png")
    print("- angular_distribution.png")

def print_statistics(hits_df, n_photons):
    print("\nSummary Statistics:")
    print(f"Total photons simulated: {n_photons}")
    print(f"Total hits recorded: {len(hits_df)}")
    print("\nHit time statistics (ns):")
    print(hits_df['time'].describe())
    print("\nUnique DOMs hit:")
    print(hits_df.groupby(['string', 'om']).size())

def main():
    # Configuration
    n_photons = 10000000
    string = 63
    dom = 20
    
    print(f"Running PPC simulation for string {string}, DOM {dom} with {n_photons} photons...")
    
    # Run simulation and get hits
    hits_df = run_ppc_and_get_hits(string, dom, n_photons)
    
    # Load geometry
    try:
        geo_df = load_geometry()
    except FileNotFoundError:
        print("Error: geometry.csv not found. Make sure it's in the same directory.")
        return
        
    # Create and save visualizations
    if not hits_df.empty:
        save_visualizations(hits_df, geo_df, string, dom)
        print_statistics(hits_df, n_photons)
    else:
        print("No hits recorded in the simulation.")

if __name__ == "__main__":
    main()
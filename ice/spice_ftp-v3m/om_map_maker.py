import pandas as pd

def generate_om_map(geo_file='geo-f2k', output_file='om.map'):
    # Read geometry file
    df = pd.read_csv(geo_file, sep='\t', 
                     names=['dom_id', 'mainboard_id', 'x', 'y', 'z', 'string', 'om'])
    
    # Write om.map file - only need to specify mDOMs (type 40)
    with open(output_file, 'w') as f:
        # Find mDOM entries (assuming they start with 'mDOM' in dom_id)
        mdom_entries = df[df['dom_id'].str.startswith('mDOM')]
        for _, row in mdom_entries.iterrows():
            f.write(f"{int(row['string'])} {int(row['om'])} 40\n")
    
    print("Generated om.map with:")
    print(f"Number of mDOM entries: {len(mdom_entries)}")
    
    print("\nFirst few lines of om.map:")
    with open(output_file, 'r') as f:
        print(f.read().splitlines()[:5])

# Run it
generate_om_map()
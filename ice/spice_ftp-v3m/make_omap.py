import pandas as pd

def generate_om_map(geo_file='geo-f2k', output_file='om.map'):
    # Read the geo-f2k file
    df = pd.read_csv(geo_file, 
                     sep='\t', 
                     names=['dom_id', 'mainboard_id', 'x', 'y', 'z', 'string', 'om'])
    
    # Extract DOM type from dom_id (assuming format like "DEgg_89_7")
    df['omtype'] = df['dom_id'].str.split('_').str[0]
    
    # Define module types
    module_types = {
        'mDOM': 100,
        'DEgg': 120,
        'PDOM': 130
    }
    
    # Write om.map file
    with open(output_file, 'w') as f:
        # For each new type of DOM
        for omtype, module_number in module_types.items():
            # Get DOMs of this type
            type_data = df[df['omtype'] == omtype]
            
            # Write entry for each DOM of this type
            for _, row in type_data.iterrows():
                f.write(f"{int(row['string'])} {int(row['om'])} {module_number}\n")
    
    # Print summary
    print("Generated om.map with:")
    for omtype in module_types.keys():
        count = len(df[df['omtype'] == omtype])
        print(f"{omtype}: {count} entries (type {module_types[omtype]})")
    
    print("\nFirst few lines preview:")
    with open(output_file, 'r') as f:
        print(f.read().splitlines()[:5])

# Run the function
generate_om_map()
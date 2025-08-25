
import shutil
import os

def reformat_geo_file(geo_path):
    # First make a backup
    backup_path = geo_path + '.backup'
    shutil.copy2(geo_path, backup_path)
    print(f"Backed up original to {backup_path}")
    
    lines = []
    print("\nSample conversions:")
    print("Original -> New format\n")
    count = 0
    
    with open(geo_path, 'r') as f:
        for line in f:
            if line.startswith('mDOM'):
                # Parse mDOM line
                parts = line.strip().split()
                string = int(parts[5])
                om = int(parts[6])
                x = float(parts[2])
                y = float(parts[3])
                z = float(parts[4])
                
                # Create new format matching IceCube style
                dom_id = f"MP{string}P{om:04d}"
                mainboard_id = f"0x{string:02x}{om:04x}{'0'*8}"
                new_line = f"{dom_id}\t{mainboard_id}\t{x:.2f}\t{y:.2f}\t{z:.2f}\t{string}\t{om}\n"
                
                if count < 3:  # Show first few conversions
                    print(f"Old: {line.strip()}")
                    print(f"New: {new_line.strip()}\n")
                    count += 1
                
                lines.append(new_line)
            else:
                lines.append(line)
    
    # Write directly back to geo-f2k
    with open(geo_path, 'w') as f:
        f.writelines(lines)
    
    print(f"Total mDOM entries reformatted: {sum(1 for line in lines if 'MP' in line)}")
    print(f"\nUpdated {geo_path}")

# Run it with the actual path
geo_file = '../ice/spice_ftp-v3m/geo-f2k'
reformat_geo_file(geo_file)
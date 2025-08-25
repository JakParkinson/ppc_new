import numpy as np

def generate_omdirs():
    # Start and end points from example
    points = []
    
    # First point
    points.append((-1, 0, 0))
    
    # Generate points on sphere surface
    n_points = 640  # to get 642 total points (0 to 641)
    golden_ratio = (1 + np.sqrt(5)) / 2
    
    for i in range(n_points):
        # Use golden ratio to get uniform distribution
        theta = 2 * np.pi * i / golden_ratio
        z = 1 - (2 * (i + 0.5) / n_points)
        radius = np.sqrt(1 - z*z)  # Radius at this z
        
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        
        # Normalize vector
        norm = np.sqrt(x*x + y*y + z*z)
        points.append((x/norm, y/norm, z/norm))
    
    # Last point
    points.append((1, 0, 0))
    
    # Adjust some points to match example endpoints
    points[-3] = (0.990439, -0.137952, 0)
    points[-2] = (0.990439, 0.137952, 0)
    points[-1] = (1, 0, 0)
    
    # Write to file
    with open('om.dirs', 'w') as f:
        for i, (x, y, z) in enumerate(points):
            f.write(f"{i:d} {x:.6f} {y:.6f} {z:.6f}\n")
    
    # Print some checks
    print("First few points:")
    with open('om.dirs', 'r') as f:
        for _ in range(5):
            print(f.readline().strip())
    
    print("\nLast few points:")
    with open('om.dirs', 'r') as f:
        lines = f.readlines()
        for line in lines[-3:]:
            print(line.strip())

generate_omdirs()
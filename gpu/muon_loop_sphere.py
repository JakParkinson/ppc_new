#!/usr/bin/env python3
import numpy as np
import sys
# DOM position (center of sphere)
x_center = 62.6
y_center = -35.2
z_center = -571.93
radius = 6.0

# F2K header
print("V 2000.1.2")
print("TBEGIN ? ? ?")

# Generate n events
n_events = 100000
for i in range(n_events):
    # Random angles for position on sphere surface
    phi = np.random.uniform(0, 2*np.pi)
    costheta = np.random.uniform(-1, 1)
    theta = np.arccos(costheta)
    # phi = 0
    # theta = 0
    # Position on sphere (6m from center)
    x = x_center + radius * np.sin(theta) * np.cos(phi)
    y = y_center + radius * np.sin(theta) * np.sin(phi)
    z = z_center + radius * np.cos(theta)
    print(x_center, y_center, z_center, x, y, z)
    print(theta, phi, np.sin(theta))
    
    # Calculate direction vector (from position to center)
    dx = x_center - x
    dy = y_center - y
    dz = z_center - z
    
    # Convert direction vector to angles
    r = np.sqrt(dx*dx + dy*dy + dz*dz)
    zenith = 180 - (np.arccos(dz/r) * 180/np.pi) 
    # Add 180° to azimuth for PPC convention
    azimuth = (np.arctan2(dy, dx) * 180/np.pi + 180) % 360
    
    print("EM 0 1 0 0 0 0")
    print(f"TR 0 0 amu {x} {y} {z} {zenith} {azimuth} 500 6 0")
    print("EE")

print("TEND ? ? ?")
print("END")

# Debug print to verify direction
print(f"# Start position: ({x}, {y}, {z})", file=sys.stderr)
print(f"# Target (center): ({x_center}, {y_center}, {z_center})", file=sys.stderr)
print(f"# Direction vector: ({dx}, {dy}, {dz})", file=sys.stderr)
print(f"# Angles: zenith={zenith}, azimuth={azimuth}", file=sys.stderr)
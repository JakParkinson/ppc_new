import random

# Load the existing data from dx.dat
with open("dx.dat", "r") as file:
    lines = file.readlines()

# Find the current highest string number
last_line = lines[-1]
current_string = int(last_line.split()[0])

# Define the parameters for the new strings
num_new_strings = 7
doms_per_string = 92
fixed_azimuth = 0
fixed_uncertainty = 0.5

# Append new strings to the data
with open("dx.dat", "a") as file:
    for i in range(1, num_new_strings + 1):
        new_string = current_string + i
        for dom in range(1, doms_per_string + 1):
            line = f"{new_string} {dom} {fixed_azimuth:.3f} {fixed_uncertainty:.6f}\n"
            file.write(line)

print("Successfully added new strings to dx.dat.")

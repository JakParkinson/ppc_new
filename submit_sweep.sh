#!/bin/bash

# Function to print usage
usage() {
    echo "Usage: $0 [-a angle] [-n num_events] [-w start,end,step]"
    echo "Options:"
    echo "  -a angle            Angle in degrees (default: 0)"
    echo "  -n num_events       Number of events (default: 100000)"
    echo "  -w start,end,step   Wavelength range and step (default: 200,500,50)"
    exit 1
}

# Initialize variables with defaults
ANGLE="0"
NUM_EVENTS="1000000"
WAVELENGTH_START="200"
WAVELENGTH_END="700"
WAVELENGTH_STEP="20"

# Parse command line options
while getopts "a:n:w:h" opt; do
    case $opt in
        a) ANGLE="$OPTARG" ;;
        n) NUM_EVENTS="$OPTARG" ;;
        w) 
           IFS=',' read -r WAVELENGTH_START WAVELENGTH_END WAVELENGTH_STEP <<< "$OPTARG"
           ;;
        h) usage ;;
        ?) usage ;;
    esac
done

echo "Submitting jobs for wavelength sweep..."
echo "Angle: $ANGLE degrees"
echo "Events: $NUM_EVENTS"
echo "Wavelength range: $WAVELENGTH_START to $WAVELENGTH_END nm, step: $WAVELENGTH_STEP nm"

# Submit jobs for each wavelength
for wavelength in $(seq "$WAVELENGTH_START" "$WAVELENGTH_STEP" "$WAVELENGTH_END"); do
    echo "Submitting job for wavelength: $wavelength nm"
    sbatch run_ppc.sh "$ANGLE" "$NUM_EVENTS" "$wavelength"
    sleep 1  # Small delay between submissions
done

echo "All jobs submitted! Check status with 'squeue -u \$USER'"

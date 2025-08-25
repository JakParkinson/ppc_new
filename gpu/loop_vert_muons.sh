#!/bin/bash

# Number of events you want to simulate
NUM_EVENTS=10
> out_muon.txt 
# Loop through and run the AWK script NUM_EVENTS times
for ((event_num = 1; event_num <= NUM_EVENTS; event_num++)); do
    # Run the AWK script and append the output to a file (out_muon_<event_num>.txt)
    ./muon_vert.awk | ./ppc 0 >> "out_muon.txt"
done


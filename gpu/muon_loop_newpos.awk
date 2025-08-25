#!/bin/awk -f
BEGIN {
    print "V 2000.1.2"
    print "TBEGIN ? ? ?"
    
    # DOM position
    x_center = 62.6
    y_center = -35.2
    z_center = -571.93
    
    # Muon parameters (fixed for all events)
    x = x_center + 6.0  # 6m left of DOM
    y = y_center
    z = z_center
    
    # Generate n events
    n_events = 10000
    for (i = 0; i < n_events; i++) {
        # Track event entry
        print "EM 0 1 0 0 0 0"
        # Note: azimuth=180 for +x direction in PPC's convention
        print "TR 0 0 amu", x, y, z, "90 0 500 0.9 0"
        print "EE"
    }
    
    print "TEND ? ? ?"
    print "END"
}

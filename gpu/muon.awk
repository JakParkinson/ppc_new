#!/bin/awk -f
BEGIN {
    print "V 2000.1.2"
    print "TBEGIN ? ? ?"

    # DOM position
    x_center = -256.0
    y_center = -521.0
    z_center = 496.07

    # Muon parameters:
    x = x_center - 6.0  # 6m left of DOM
    y = y_center
    z = z_center
    
    # Track event entry
    print "EM 0 1 0 0 0 0"
    
    # TR gen_num igen_num particle_type x y z zenith azimuth length energy time
    #    0      0       amu           x y z 90     0       500    0.9    0
    print "TR 0 0 amu", x, y, z, "90 180 500 0.9 0"
    
    # Event end marker
    print "EE"
    print "TEND ? ? ?"
    print "END"
}

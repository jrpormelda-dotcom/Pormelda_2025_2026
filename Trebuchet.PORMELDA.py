import math
ang = float(input("enter launch angle (degrees):"))
mhd = float(input("enter maximum distance (meters):"))
g = 9.80

def compute_speed (ang,mhd):
    global g
    ang = (math.radians(ang))
    speed = float(round(math.sqrt(g*mhd/(math.sin(2*ang))),2)) 
    return speed

print("Required launch speed:",compute_speed (ang, mhd), "m/s")
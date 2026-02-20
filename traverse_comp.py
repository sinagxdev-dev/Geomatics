import math

def compLatDep(dist, bearing):
    ns, deg, min, sec, ew = bearing
    
    # Convert DMS to decimal degrees
    angle = deg + min/60 + sec/3600
    
    # Convert to radians
    rad = math.radians(angle)
    
    # Calculate latitude and departure
    lat = dist * math.cos(rad)
    dep = dist * math.sin(rad)
    
    # Apply direction signs
    if ns == 'S':
        lat = -lat
    if ew == 'W':
        dep = -dep
    
    return round(lat, 3), round(dep, 3)


def getSum(data, col):
    total = 0
    for row in data:
        total += row[col]
    return round(total, 3)


def getMisclosure(e_lat, e_dep, tot_dist):
    # Linear Error of Closure (LEC) = sqrt(e_lat^2 + e_dep^2)
    lec = math.sqrt(e_lat**2 + e_dep**2)
    
    # Relative Error of Closure (REC) = 1 : (tot_dist / lec)
    rec_value = round(tot_dist / lec)
    rec = f"1:{rec_value}"
    
    return lec, rec


def compAdj(un_adj, dist, error, tot_dist):
    # Compass Rule: Correction = - (distance / total_distance) * error
    correction = -(dist / tot_dist) * error
    adj_val = un_adj + correction
    
    return round(adj_val, 4)

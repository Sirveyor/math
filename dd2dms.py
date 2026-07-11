import os
import math
DEGSYM= "°"

def dd2dms(angle):
    df, d = math.modf(angle) # df = decimal part of angle, d = degrees
    m = df * 60              # m = minutes
    sf , _ = math.modf(m)    # sf = decimal part of m (minutes)
    s = sf * 60              # s = seconds
    return(f"{int(d)}{DEGSYM}{int(m)}'{s}\"")

print(dd2dms(45.5))


def dms2dd(angle):
    df, d = math.modf(angle)    # df = decimal part of angle, d = degrees
    mf, mp = math.modf(df * 100) # mf = decimal part of m (minutes), m = minutes
    s = mf * 100
    dd = (((s / 60) + m) / 60) + d
    return(dd)

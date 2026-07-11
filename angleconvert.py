# Function to work with degrees minutes and seconds
import math

# Constents
DEGSYM= "°"

# Build a formated string
def string_builder(d, m, s):
    d = int(d)
    m = int(m)
    s = float(s)
    return f"{d}{DEGSYM}{m:02d}'{s:05.2f}\""

def format_dms(angle: float) -> float: 
    
    return(f"{angle:.6f}")

# Convert decimal degrees to degrees minute and seconds (dd.mmss##) for printing
def dd2dms(angle):
    df, d = math.modf(angle)  # df = decimal part of angle, d = degrees
    m = df * 60               # m = minutes
    sf , _ = math.modf(m)     # sf = decimal part of m (minutes)
    s = sf * 60               # s = seconds
    # return(f"{int(d)}{DEGSYM}{int(m)}'{s:.2f}\"")
    return string_builder(d, m, s)

# Covert degrees minutes and seconds (dd.mm.ss##) into decimal degrees for calculations.
def dms2dd(angle: float) -> float:
    # Convert float to 6 decimal string
    angle = format_dms(angle)         

    # Find the decimal point
    dot = angle.find(".")
    
    # Extract the angle components
    sp = int(angle[dot+3:dot+5])    # Extract the seconds
    mp = int(angle[dot+1: dot+3])  # Extract the minutes
    # Fractional seconds
    frac = angle[dot+5:]
    fsp = float("0." + frac) if frac else 0.0

    # Total seconds
    ts = round(sp + fsp, 2)

    # Convert to decimal degrees
    dd: float = int(angle[:dot]) + (mp / 60) + (ts / 3600)

    return(dd)


    




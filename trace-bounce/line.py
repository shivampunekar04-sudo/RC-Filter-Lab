"""Lossless, uniform PCB line. Time in ns, resistance in ohms."""
from math import inf, isfinite


def arrivals(rs, z=50, load=inf, supply=3.3, delay=1, count=24):
    """Return (time, voltage increment at load) for successive round trips."""
    if not all(map(isfinite, (rs, z, supply, delay))) or min(z, supply, delay) <= 0:
        raise ValueError("positive finite z, supply and delay required")
    if rs < 0 or not load >= 0 or type(count) is not int or count < 1:
        raise ValueError("invalid termination or reflection count")
    source = (rs-z)/(rs+z)
    end = 1 if load == inf else (load-z)/(load+z)
    delta = supply*z/(rs+z)*(1+end)
    events = []
    for n in range(count):
        events.append(((2*n+1)*delay, delta))
        delta *= source*end
    return events


def voltage(events, time, rise=0):
    """Superpose delayed ramps. An ideal step includes its left endpoint."""
    if not isfinite(time) or not isfinite(rise) or rise < 0:
        raise ValueError("invalid time or rise")
    return sum(dv * (min(1, (time-t)/rise) if rise else 1)
               for t, dv in events if t <= time)

"""Independent time-stepped line with voltage/current boundary conditions."""
from collections import deque
from math import inf


def simulate(rs, z, load, ticks, rise, width, steps):
    # Each queue transports one direction of travel for one flight time.
    forward = deque([0.0]*ticks)
    backward = deque([0.0]*ticks)
    for i in range(steps):
        drive = 3.3*(min(i/rise, 1)-min(max(i-width, 0)/rise, 1))
        a, b = forward.popleft(), backward.popleft()
        # At each end the incoming wave looks like twice its voltage
        # in series with the line impedance. Solve by KCL.
        near = drive if not rs else (drive/rs+2*b/z)/(1/rs+1/z)
        far = 0 if not load else (2*a/z)/(1/z+1/load)
        forward.append(near-b)
        backward.append(far-a)
        yield far

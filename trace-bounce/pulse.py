"""Exact extrema of the truncated piecewise-linear response."""
from line import voltage


def pulse(events, width, rise):
    if not 0 < rise <= width:
        raise ValueError("require 0 < rise <= pulse width")
    return sorted(events + [(t+width, -dv) for t, dv in events])


def vertices(events, rise):
    if rise <= 0:
        raise ValueError("use a nonzero rise for continuous traces")
    times = sorted({0} | {t+offset for t, _ in events for offset in (0, rise)})
    return [(t, voltage(events, t, rise)) for t in times]


def crossings(points, threshold):
    """Each entry into the high state starts a rising crossing."""
    return [t+(threshold-v)*(u-t)/(w-v)
            for (t, v), (u, w) in zip(points, points[1:])
            if v < threshold <= w]

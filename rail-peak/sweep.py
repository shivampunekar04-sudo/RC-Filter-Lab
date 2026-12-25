"""Find sampled impedance peaks and refine the worst local maximum."""
from math import log, exp
from pdn import rail


def grid(n=601):
    if n < 2:
        raise ValueError("need at least two samples")
    return [1e6*30**(i/(n-1)) for i in range(n)]


def peak(network, n=601):
    freq = grid(n)
    def mag(f):
        return abs(rail(network, f))
    k = max(range(n), key=lambda i: mag(freq[i]))
    if k in (0, n-1):
        return freq[k], mag(freq[k])
    lo, hi = map(log, (freq[k-1], freq[k+1]))
    for _ in range(50):
        a, b = (2*lo+hi)/3, (lo+2*hi)/3
        if mag(exp(a)) < mag(exp(b)):
            lo = a
        else:
            hi = b
    f = exp((lo+hi)/2)
    return f, mag(f)

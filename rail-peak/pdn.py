"""One-port small-signal impedance. SI units throughout."""
from dataclasses import dataclass
from math import isfinite, tau


@dataclass(frozen=True)
class Branch:
    r: float
    l: float
    c: float = None  # None denotes the regulator feed

    def __post_init__(self):
        values = (self.r, self.l) if self.c is None else (self.r, self.l, self.c)
        if not all(isfinite(x) and x > 0 for x in values):
            raise ValueError("use positive finite component values")

    def z(self, hz):
        if not isfinite(hz) or hz <= 0:
            raise ValueError("frequency must be positive and finite")
        w = tau*hz
        return complex(self.r, w*self.l - (1/(w*self.c) if self.c else 0))


def rail(branches, hz):
    y = sum(1/b.z(hz) for b in branches)
    if not y:
        raise ValueError("empty network")
    return 1/y

"""Print one low-pass square pulse and its response as CSV."""
import argparse
import csv
import math
import sys
from loaded import model


def pulse(r_kohm, c_nf, width_us, load_kohm=math.inf, source_kohm=0):
    """Unit pulse, initially discharged capacitor, exact piecewise solution."""
    gain, tau, _ = model(r_kohm, c_nf, source_kohm, load_kohm)
    if not 0 < width_us <= 1e12:
        raise ValueError('Pulse duration must be positive and at most 1e12 us')
    for i in range(100):
        t = width_us * i / 100
        yield t, 1, -gain * math.expm1(-t / tau)
    peak = -gain * math.expm1(-width_us / tau)
    for i in range(101):
        yield width_us + tau * i / 20, 0, peak * math.exp(-i/20)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('r_kohm', type=float)
    p.add_argument('c_nf', type=float)
    p.add_argument('width_us', type=float)
    p.add_argument('--load-kohm', type=float, default=math.inf)
    p.add_argument('--source-kohm', type=float, default=0)
    try:
        rows = list(pulse(**vars(p.parse_args())))
    except ValueError as error:
        p.error(str(error))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['time_us', 'input_V', 'output_V'])
    writer.writerows(rows)

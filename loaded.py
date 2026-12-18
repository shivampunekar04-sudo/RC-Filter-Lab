"""Low-pass response including source and instrument resistance."""
import argparse
import math


def model(r_kohm, c_nf, source_kohm=0, load_kohm=math.inf):
    """Return DC voltage gain, time constant in us, and relative -3 dB frequency."""
    if not (0 < r_kohm <= 1e6 and 0 < c_nf <= 1e9 and
            0 <= source_kohm <= 1e6 and load_kohm > 0):
        raise ValueError('Check positive R, C and load, and nonnegative source resistance')
    series = source_kohm + r_kohm
    gain = 1 / (1 + series / load_kohm)
    tau = series * gain * c_nf
    if not tau or not math.isfinite(1e6 / tau):
        raise ValueError('Time constant outside numerical range')
    return gain, tau, 1e6 / (2 * math.pi * tau)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('r_kohm', type=float)
    parser.add_argument('c_nf', type=float)
    parser.add_argument('--source', type=float, default=0, help='series source resistance in kOhm')
    parser.add_argument('--load', type=float, default=math.inf, help='parallel load in kOhm')
    args = parser.parse_args()
    try:
        gain, tau, pole = model(args.r_kohm, args.c_nf, args.source, args.load)
    except ValueError as error:
        parser.error(str(error))
    print(f'DC gain {gain:.6g} V/V, tau {tau:.6g} us, pole {pole:.6g} Hz')

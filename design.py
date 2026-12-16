"""Choose a standard E12 resistor for a target cutoff and a fixed capacitor."""
import argparse
from math import isfinite, pi

E12 = (1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2)
RESISTORS = tuple(base * 10**n for n in range(7) for base in E12) + (1e7,)


def choose(target_hz, cap_nf, r_tol=5, c_tol=10):
    """Return ohms and nominal, lowest and highest cutoff frequencies in Hz."""
    if not isfinite(target_hz) or target_hz <= 0 or not 0.001 <= cap_nf <= 1e6:
        raise ValueError("Use positive Hz and 0.001 to 1,000,000 nF.")
    if not (0 <= r_tol < 100 and 0 <= c_tol < 100):
        raise ValueError("Both tolerances must be between 0 and 100% (exclusive of 100).")

    def cutoff(ohms):
        return 1e9 / (2 * pi * ohms * cap_nf)

    if not cutoff(1e7) <= target_hz <= cutoff(1):
        raise ValueError("Target outside the 1 ohm to 10 megohm range. Change C.")
    r = min(RESISTORS, key=lambda value: abs(cutoff(value) - target_hz))
    nominal = cutoff(r)
    dr, dc = r_tol / 100, c_tol / 100
    return r, nominal, nominal / ((1 + dr) * (1 + dc)), nominal / ((1 - dr) * (1 - dc))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target_hz", type=float)
    parser.add_argument("cap_nf", type=float)
    parser.add_argument("--r-tol", type=float, default=5, help="Resistor tolerance in percent")
    parser.add_argument("--c-tol", type=float, default=10, help="Capacitor tolerance in percent")
    args = parser.parse_args()
    try:
        r, fc, low, high = choose(args.target_hz, args.cap_nf, args.r_tol, args.c_tol)
    except ValueError as error:
        parser.error(str(error))
    print(f"R = {r:g} ohms, cutoff = {fc:.6g} Hz ({fc / args.target_hz - 1:+.2%})")
    print(f"Worst-case cutoff range = {low:.6g} to {high:.6g} Hz")

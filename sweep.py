"""Generate a CSV sweep using the complex voltage divider for each RC circuit."""
import argparse
import csv
import sys
from cmath import phase
from math import degrees, log10, pi


def sweep(r_kohm, c_nf):
    if not (0.001 <= r_kohm <= 10000 and 0.001 <= c_nf <= 1e6):
        raise ValueError("Use 0.001 to 10000 kOhm and 0.001 to 1000000 nF.")
    r, c = r_kohm * 1e3, c_nf * 1e-9
    for step in range(-200, 201):
        frequency = 10 ** (step / 100) / (2 * pi * r * c)
        zc = 1 / (2j * pi * frequency * c)
        lp, hp = zc / (r + zc), r / (r + zc)
        yield (frequency, 20 * log10(abs(lp)), degrees(phase(lp)),
               20 * log10(abs(hp)), degrees(phase(hp)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r_kohm", type=float)
    parser.add_argument("c_nf", type=float)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    try:
        data = list(sweep(args.r_kohm, args.c_nf))
    except ValueError as error:
        parser.error(str(error))
    writer.writerow(["frequency_Hz", "low_dB", "low_deg", "high_dB", "high_deg"])
    writer.writerows(data)

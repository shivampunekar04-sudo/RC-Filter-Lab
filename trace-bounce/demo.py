"""Export receiver waveforms and report false rising edges."""
import argparse
import csv
import sys
from line import arrivals, voltage
from pulse import pulse, vertices, crossings
from select_r import rank


def traces(width, rise):
    for part in (0, rank()[0][0], 35):
        events = pulse(arrivals(15+part), width, rise)
        yield part, events


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--rise', type=float, default=.4)
    parser.add_argument('--width', type=float, default=8)
    args = parser.parse_args()
    if not 0 < args.rise <= args.width <= 30:
        parser.error("require 0 < rise <= width <= 30 ns")
    cases = list(traces(args.width, args.rise))
    for part, events in cases:
        points = vertices(events, args.rise)
        values = [v for _, v in points]
        hits = crossings(points, 2.6)
        print(f"{part} ohm: {min(values):.3f} to {max(values):.3f} V, "
              f"{len(hits)} rising crossings at 2.6 V", file=sys.stderr)
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['ns']+[f'V_{r}ohm' for r, _ in cases])
    for i in range(int((args.width+args.rise+14)*20)+1):
        out.writerow([f'{i/20:.2f}']+[f'{voltage(e,i/20,args.rise):.6f}' for _, e in cases])


if __name__ == '__main__':
    main()

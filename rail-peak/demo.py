"""CSV on stdout, summary on stderr. Probe current in milliamps."""
import argparse
import math
import sys
from board import board
from optimize import rank
from pdn import rail
from sweep import grid, peak


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--ma', type=float, default=100)
    args = parser.parse_args()
    if not math.isfinite(args.ma) or args.ma <= 0:
        parser.error("expected positive finite mA")
    r = rank()[0][0]
    cases = {'bulk': board()[:2], 'pair': board(), f'damped_{r}mohm': board(r)}
    for name, net in cases.items():
        f, z = peak(net)
        print(f'{name}: {f/1e6:.4f} MHz, {1000*z:.2f} mOhm, '
              f'{args.ma*z:.2f} mV peak', file=sys.stderr)
    print('MHz,'+','.join(name+'_mohm' for name in cases))
    for f in grid():
        print(f'{f/1e6:.7f},'+','.join(f'{abs(rail(net,f))*1000:.5f}' for net in cases.values()))


if __name__ == '__main__':
    main()

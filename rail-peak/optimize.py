"""Minimax search over eight corners and a discrete resistor list."""
from itertools import product
from board import board
from sweep import peak

PARTS = (0, 10, 22, 33, 47, 68, 82, 100, 120, 150, 180, 220, 330, 470)


def rank():
    rows = []
    for r in PARTS:
        cases = []
        for b, c, l in product((.8, 1.2), (.8, 1.2), (.6, 1.4)):
            f, z = peak(board(r, b, c, l))
            cases.append((z, f, b, c, l))
        z, f, b, c, l = max(cases)
        rows.append((r, z*1000, f/1e6, b, c, l))
    return sorted(rows, key=lambda row: (row[1], row[0]))


if __name__ == '__main__':
    print('added_mohm,worst_mohm,frequency_MHz,bulk_C_ratio,local_C_ratio,local_L_ratio')
    for r, z, f, b, c, l in rank():
        print(f'{r},{z:.5f},{f:.6f},{b},{c},{l}')

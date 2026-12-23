"""Rank series parts by worst absolute first-step error over PCB corners."""
from itertools import product
from line import arrivals

PARTS = (0, 10, 15, 18, 22, 27, 33, 39, 47, 56, 68)


def corners(part):
    for driver, z, scale in product((12, 18), (45, 55), (.99, 1.01)):
        v = arrivals(driver+part*scale, z, count=1)[0][1]
        yield driver, z, scale, v


def rank(parts=PARTS):
    rows = []
    for part in parts:
        values = [v for *_, v in corners(part)]
        rows.append((part, min(values), max(values), max(abs(v-3.3) for v in values)))
    return sorted(rows, key=lambda row: (row[-1], row[0]))


if __name__ == '__main__':
    print("series_ohm,min_V,max_V,worst_error_V")
    for part, lo, hi, err in rank():
        print(f"{part},{lo:.5f},{hi:.5f},{err:.5f}")

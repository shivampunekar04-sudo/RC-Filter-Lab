"""Assumed effective capacitances and total loop inductances."""
from pdn import Branch
from math import isfinite

FEED = Branch(.04, 12e-9)
BULK = Branch(.012, 2e-9, 1e-6)
LOCAL = Branch(.008, .5e-9, 100e-9)


def board(extra_mohm=0, bulk=1, local=1, loop=1):
    if not isfinite(extra_mohm) or extra_mohm < 0:
        raise ValueError("negative or invalid damping")
    return (FEED, Branch(BULK.r, BULK.l, BULK.c*bulk),
            Branch(LOCAL.r+extra_mohm/1000, LOCAL.l*loop, LOCAL.c*local))

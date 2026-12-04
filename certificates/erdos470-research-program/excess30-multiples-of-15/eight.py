"""Independently audit the eight-distinct-prime boundary at E=30 and 15|N."""
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path
lib = run_path(str(Path(__file__).with_name('audit15.py')))
small = (13,17,19,23)
rough = (31,37,41,43,47,53)
surviving = []
for k in (4,5,6):
    for j in range(7-k):
        for local in combinations(small,j):
            if not lib['missing30'](local):
                continue
            upper = prod(Fraction(p,p-1) for p in (*local,*rough[:k]))
            if 4*upper > 5:
                surviving.append((local,k))
assert surviving == [((13,19),4),((13,23),4)]
for local,k in surviving:
    found, counts = lib['search'](local,k)
    print(local,k,counts,sorted(found),flush=True)
    if found:
        raise RuntimeError('Check this candidate immediately')

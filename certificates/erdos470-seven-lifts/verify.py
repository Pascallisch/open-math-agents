"""Verify every subset and cover the seven-dimensional exponent domain independently."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
import json


def possible_supports():
    def visit(primes, numerator, denominator):
        remaining = 7 - len(primes)
        if remaining == 0:
            if numerator > 2*denominator:
                yield primes
            return
        assert numerator < 2*denominator
        q = primes[-1] + 2 if primes else 3
        while numerator*q**remaining > 2*denominator*(q-1)**remaining:
            if gcd(q,385) == 1 and all(q % trial for trial in range(2, isqrt(q)+1)):
                yield from visit(primes + (q,), numerator*q, denominator*(q-1))
            q += 2
    return set(visit((),1,1))


@cache
def index(p, a):
    if a is None:
        return Fraction(p,p-1)
    return sum(Fraction(1,p**k) for k in range(a+1))


def verify_certificate(primes, exponents, excluded):
    assert len(exponents)==len(primes) and all(type(e) is int and e >= 1 for e in exponents)
    dlist = [1]
    for p, e in zip(primes, exponents):
        dlist = [d*p**i for i in range(e+1) for d in dlist]
    n = max(dlist)
    excess = sum(dlist) - 2*n
    omitted = set(excluded)
    assert len(omitted)==len(excluded) and all(type(d) is int for d in omitted)
    assert omitted <= set(dlist) - {n} and sum(omitted)==excess
    assert sum(d for d in dlist if d != n and d not in omitted)==n
    # No maximal proper divisor of this core is nondeficient.
    for p, e in zip(primes, exponents):
        power = p**e
        assert sum(d for d in dlist if d % power != 0) < 2*(n//p)
    return n


def check_coverage(primes, cores, stats):
    def visit(lower, upper):
        upper_index = prod(index(p,a) for p,a in zip(primes, upper))
        if upper_index <= 2:
            assert upper_index<2 or any(a is None for a in upper)
            stats['deficient boxes'] += 1
            return
        feasible = [v for v in cores if all(u is None or x<=u for x,u in zip(v,upper))]
        assert feasible, ('uncovered abundant exponents',primes,lower,upper)
        v = min(feasible,key=lambda row: (sum(max(0,x-l) for l,x in zip(lower,row)),row))
        # Partition the complement of this certified core by the first failed coordinate.
        floor = list(lower)
        for i, x in enumerate(v):
            if floor[i] < x:
                cap = list(upper)
                cap[i] = x-1
                visit(tuple(floor),tuple(cap))
                floor[i] = x
        stats['boxes covered by a divisor'] += 1
    visit((1,)*len(primes),(None,)*len(primes))


def run(path):
    rows = json.loads(path.read_text())
    supports = possible_supports()
    assert len(rows)==len(supports) and {tuple(r['primes']) for r in rows}==supports
    stats = Counter()
    largest = 0
    max_weight = 0
    for record in rows:
        primes = tuple(record['primes'])
        cores = [tuple(r['e']) for r in record['cores']]
        assert len(cores)==len(set(cores))
        for row in record['cores']:
            largest=max(largest,verify_certificate(primes,row['e'],row['omit']))
            max_weight=max(max_weight,sum(row['e']))
            stats['verified subsets']+=1
        check_coverage(primes,cores,stats)
    print('supports',len(supports),'verified divisor subsets',stats['verified subsets'])
    print('deficient upper boxes',stats['deficient boxes'],'boxes covered by a divisor',stats['boxes covered by a divisor'])
    print('largest core',largest,'largest core exponent sum',max_weight)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('certificate',type=Path)
    run(parser.parse_args().certificate)

"""Classify odd factors of the divisor sum of a coprime squarefree abundant number."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import cache
from math import isqrt, prod
import json


def prime_flags(n):
    sieve = bytearray([1]) * (n+1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p:n+1:p] = bytes((n-p*p)//p+1)
    return sieve


def even_smooth(primes, bound):
    def visit(i, value):
        if i == len(primes):
            yield value
            return
        while value <= bound:
            yield from visit(i+1, value)
            value *= primes[i]
    yield from visit(0, 2)


def log_lower(x):
    z = (x-1)/(x+1)
    assert 0 <= z < 1
    return 2*sum(z**k/k for k in (1,3,5))


def run(bound, slots):
    flags = prime_flags(bound)
    @cache
    def assess(prefix):
        mass = prod((F(q,q-1) for q in prefix), start=F(1))
        shifts = list(even_smooth((2,)+prefix, bound))
        primes = sorted(m-1 for m in shifts if flags[m-1] and m-1 not in prefix)
        local = F(prod(p+1 for p in primes), prod(primes))
        uncounted = mass - sum(F(1,m) for m in shifts)
        assert uncounted > 0
        tail = F(bound+1,bound)*uncounted
        return mass, local, tail, primes

    possible = []
    layers = [0]*(slots+1)
    cuts = []
    margin_scale = 10**8
    def explore(prefix, last, left):
        mass, local, tail, bases = assess(prefix)
        layers[len(prefix)] += 1
        if local >= 2:
            assert left == 0, 'a qualifying proper prefix allows larger prime sets'
            compulsory = [
                p for p in bases if (u := local*F(p,p+1)) < 2 and tail < log_lower(2/u)
            ]
            # Each listed deletion makes the infinite upper index less than two.
            possible.append(dict(primes=prefix, lower_index_floor=local.numerator*margin_scale//local.denominator,
                                 compulsory=compulsory))
            return
        gap = log_lower(2/local)
        assert gap > tail, ['increase the exact prime threshold', prefix]
        if not left:
            return
        for q in range(last+2, bound, 2):
            if not flags[q]:
                continue
            more = F(2*q,2*q-1)*mass*(F(q,q-1)**left-1)
            if gap >= tail+more:
                cuts.append([prefix,q,left])
                return
            explore(prefix+(q,),q,left-1)
        raise ValueError('prime bound too small for final cut')
    explore((),1,slots)
    return dict(bound=bound,slots=slots,scale=margin_scale,
                visited=layers,cuts=cuts,survivors=possible)


if __name__ == '__main__':
    args = ArgumentParser()
    args.add_argument('--bound',type=int,default=1_000_000)
    args.add_argument('--slots',type=int,default=3)
    opt = args.parse_args()
    print(json.dumps(run(opt.bound,opt.slots),indent=2))

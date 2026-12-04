"""Exact upper bounds on later reciprocal-prime intervals from a finite Selberg sieve."""
from array import array
from fractions import Fraction
from math import factorial
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sieve import lower_log_ratio

SCALE = 10**12
LEVELS = (100, 200, 400, 800, 1600, 3200, 6400, 12800, 25600,
          51200, 102400, 204800, 409600, 819200, 1638400)


def sieve_constants(has_thirteen):
    end = max(LEVELS)
    # For squarefree d coprime to 6, w(d) counts the forbidden CRT tuples
    # and h(d) = w(d) / product over p|d of (p - w(p)).
    numerator = array('I', [1]) * (end+1)
    denominator = array('I', [1]) * (end+1)
    prime_flags = bytearray([1]) * (end+1)
    for p in range(2, end+1):
        if not prime_flags[p]:
            continue
        if p*p <= end:
            prime_flags[p*p::p] = bytes((end-p*p)//p+1)
        if p in (2, 3):
            for j in range(p, end+1, p):
                numerator[j] = 0
            continue
        w = 3 if p % 12 == 7 or (p == 13 and has_thirteen) else 1
        for j in range(p, end+1, p):
            numerator[j] *= w
            denominator[j] *= p-w
        for j in range(p*p, end+1, p*p):
            numerator[j] = 0
    snapshots = {}
    levels = set(LEVELS)
    b = g = 0
    for d in range(1,end+1):
        b += numerator[d]
        g += SCALE*numerator[d]//denominator[d]
        if d in levels:
            snapshots[d] = (b, g)
    return snapshots


def main():
    # The positive Taylor polynomial for exp(2.303) already exceeds 10.
    assert sum(Fraction(2303,1000)**k / factorial(k) for k in range(16)) > 10
    profile = sys.argv[1] if len(sys.argv) == 2 else 'pure'
    assert profile in ('pure', 'thirteen', 'large')
    name = 'billion-thirteen.json' if profile == 'thirteen' else 'billion.json'
    initial = json.loads(Path(__file__).with_name(name).read_text())
    assert initial['bound'] == 10**9 and initial['sieve_limit'] == 10000
    tables = sieve_constants(profile == 'thirteen')
    gap = lower_log_ratio(profile) - Fraction(initial['weight'], initial['scale'])
    x = initial['bound']
    rows = []
    while gap > 0:
        y = 10*x
        log_upper = Fraction(2303, 1000) + Fraction(1, x-1)
        choices = []
        for d, (b, g) in tables.items():
            assert d < x and g > 0
            cost = log_upper*SCALE/(12*g) + Fraction(b*b, x-1)
            choices.append((cost, d))
        cost, level = min(choices)
        gap -= cost
        left = gap*y
        count = max(0, left.numerator//left.denominator+1)
        rows.append(dict(x=x, y=y, level=level, B=tables[level][0],
                         G_scaled_lower=tables[level][1], primes_above=count))
        x = y
    print(json.dumps(dict(profile=profile, scale=SCALE, intervals=rows), indent=2))


if __name__ == '__main__':
    main()

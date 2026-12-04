"""Independent rational sweep, enumerating ranges of primes and exponents."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod, isqrt
from pathlib import Path
import json


@cache
def prime_after(n):
    n += 1
    while n < 2 or any(n % d == 0 for d in range(2, isqrt(n)+1)):
        n += 1
    return n


@cache
def index(p, e):
    return sum((F(1, p**i) for i in range(e+1)), F(0))


def independent(rank):
    stack = [((), 3)]
    passed = []
    visits = 0
    while stack:
        factors, start = stack.pop()
        visits += 1
        low = high = F(1)
        thresholds = []
        choices = []
        for i, (p, e, fixed) in enumerate(factors):
            low *= index(p, e)
            high *= index(p, e) if fixed else F(p, p-1)
            thresholds.append(1 - F(1, p**(e+1)))
            if not fixed:
                choices.append((p**e*(p-1), i))
        if low >= 2:
            continue
        p = start
        for i in range(rank-len(factors)):
            high *= F(p,p-1)
            thresholds.append(1-F(1,p*p))
            p = prime_after(p)
        if any(high/2 <= limit for limit in thresholds):
            continue
        if len(factors) != rank:
            choices.append((start-1, len(factors)))
        if not choices:
            n = prod(p**e for p,e,_ in factors)
            ds = sorted(prod(term) for term in product(*[
                [p**i for i in range(e+1)] for p,e,_ in factors]))
            # Reciprocal form of the gap test at t=n/x, accumulated exactly.
            reciprocal_sum = F(0)
            for t in ds:
                assert reciprocal_sum + F(2,t) <= 2, (n,t)
                reciprocal_sum += F(1,t)
            passed.append(n)
            continue
        _, axis = min(choices)
        if axis == len(factors):
            # Four disjoint singleton bases and one unbounded tail cutoff.
            prime = start
            for _ in range(4):
                nxt = prime_after(prime)
                stack.append((factors+((prime,1,False),), nxt))
                prime = nxt
            stack.append((factors, prime))
        else:
            p,e,_ = factors[axis]
            for level, fixed in ((e,True),(e+1,True),(e+2,False)):
                stack.append((factors[:axis]+((p,level,fixed),)+factors[axis+1:],start))
    return visits, sorted(passed)


for k in range(1,5):
    visits, selected = independent(k)
    expected = json.loads(Path(__file__).with_name(f'rank-{k}.json').read_text())
    assert selected == [n for n,d,g in expected['leaves']]
    assert not expected['failures']
    print(f'rank={k} rational boxes={visits} matched candidates={len(selected)}')

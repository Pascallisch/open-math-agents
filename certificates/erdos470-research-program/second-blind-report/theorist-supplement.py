"""Verify the certificate list and independently cover all exponent tuples."""
import json
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod


def primes(maximum):
    return [p for p in range(3, maximum+1, 2)
            if all(p % d for d in range(3, isqrt(p)+1, 2))]


def ratio(p, exponent):
    if exponent is None:
        return Fraction(p, p-1)
    return Fraction(sum(p**j for j in range(exponent+1)), p**exponent)


def exponent_cells(base, caps):
    tables = []
    for p, cap in zip(base, caps):
        tables.append([(p**a, ratio(p, None if a == cap else a))
                       for a in range(1,cap+1)])
    for cell in product(*tables):
        yield prod(x[0] for x in cell), prod(x[1] for x in cell)


def possible_supports():
    three = [(3,5,7), (3,5,11), (3,5,13)]
    yield from three
    for p,q in combinations(primes(31)[1:],2):
        if ratio(3,None)*ratio(p,None)*ratio(q,None)**2 <= 2:
            continue
        base = (3,p,q)
        # A uniform box cutoff independently checks the prefix bound.
        hi = max(bound for low_n,bound in exponent_cells(base,[8]*3)
                 if sum(d for d in divisors_from_signature(low_n,base)) < 2*low_n)
        assert hi < 2
        r_bound = Fraction(2, 2-hi)
        for r in primes(int(r_bound)):
            if q < r < r_bound:
                yield (3,p,q,r)


def divisors_from_signature(n, base):
    choices = []
    for p in base:
        powers = [1]
        while n % p == 0:
            n //= p
            powers.append(powers[-1]*p)
        choices.append(powers)
    assert n == 1
    return [prod(t) for t in product(*choices)]


def main():
    with open("certificates.json") as source:
        rows = json.load(source)
    assert len({r['number'] for r in rows}) == len(rows)
    greedy_failures = 0
    for r in rows:
        base, aa, n = r['primes'], r['exponents'], r['number']
        assert prod(p**a for p,a in zip(base,aa)) == n
        divisors = divisors_from_signature(n,base)
        proper = set(divisors) - {n}
        omitted = r['omitted']
        assert set(omitted) <= proper and len(omitted)==len(set(omitted))
        assert sum(proper-set(omitted)) == n
        assert sum(omitted) == r['excess']
        assert all(sum(d for d in divisors if (n//p)%d == 0)<2*(n//p)
                   for p in base)
        residue = r['excess']
        for d in sorted(proper,reverse=True):
            if d <= residue:
                residue -= d
        greedy_failures += int(residue>0)
    tested = set()
    cells = 0
    for base in possible_supports():
        tested.add(base)
        relevant = [row for row in rows if set(row['primes']) <= set(base)]
        signatures = [(row['number'], dict(zip(row['primes'],row['exponents'])))
                      for row in relevant]
        caps = [max((sig.get(p,1) for _,sig in signatures),default=1) for p in base]
        for low_n, hi in exponent_cells(base,caps):
            cells += 1
            assert hi < 2 or any(low_n % divisor == 0 for divisor,_ in signatures)
    assert all(tuple(r['primes']) in tested for r in rows)
    print('Verified',len(rows),'certificates,',len(tested),'supports,',cells,
          'exponent boxes,',greedy_failures,'descending greedy failures.')


if __name__ == '__main__':
    main()

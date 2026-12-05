"""Exact controls for the small-base and reserved-coin center transfers."""
from math import isqrt


def proper(n):
    lo, hi = [], []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            lo.append(d)
            if d*d != n:
                hi.append(n//d)
    return (lo + hi[::-1])[:-1]


def stats(n, f):
    total = gap = 0
    mask = 1
    for d in proper(n):
        gap = max(gap, d-total)
        total += d
        mask |= mask << d
    middle = (1 << (total-2*f+1))-1
    assert (mask >> f) & middle == middle
    if total >= n+f:
        assert (mask >> (total-n)) & 1
    return total, gap


def tests(m, f, p):
    s,g = stats(m,f)
    d = m-s
    assert d>0 and m%p and len(proper(p))==1
    a = s-2*f+1
    return (p*g<=a and p*s-2*f+1>=m,
            d+2*f-1<=p<=a and p*g<=s+m-2*f+1)


assert stats(315,3)==(309,2)
assert tests(315,3,11)==(True,True)
assert tests(315,3,157)==(False,True)
assert tests(315*157,3,163)[0]
for n in (315*11,315*11**2,315*11**3,315*157,315*157**2,315*157*163):
    s,g = stats(n,3)
    assert g==2
    print(n, 'excess', s-n, 'proper gap', g, 'center radius',3)

n = 81081
s,g = stats(n,7)
assert g == 3 and s-n == 462
assert [(p,sum(proper(n//p))-n//p) for p in (3,7,11,13)] == [
    (3,-294),(7,-2838),(11,-1190),(13,-858)]
print(n, 'strictly primitive abundant, excess', s-n, 'proper gap',g)

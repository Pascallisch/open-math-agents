"""Exact exhaustive d=6 small-m replay for all exponents, no dependencies."""
from fractions import Fraction as F
from itertools import count, product
from math import isqrt, prod


def prime(x):
    return x > 1 and all(x % k for k in range(2, isqrt(x) + 1))


def supports(m):
    i = F(m - 3, m)
    for p in count(m - 4, 2):
        j = i * F(p, p - 1)
        if j * F(p, p - 1) ** 2 <= 1:
            return
        if p == m or not prime(p):
            continue
        for q in count(p + 2, 2):
            k = j * F(q, q - 1)
            if k * F(q, q - 1) <= 1:
                break
            if q == m or not prime(q):
                continue
            for r in count(q + 2, 2):
                h = k * F(r, r - 1)
                if h <= 1:
                    break
                if r != m and prime(r):
                    yield (p, q, r), h


def minimal(ps, saturation):
    boxes = set()
    def visit(es, ceiling):
        if ceiling <= 1:
            return
        free = [i for i, e in enumerate(es) if not e]
        def adjustment(i, e):
            return 1 - F(1, ps[i] ** (e + 1))
        for b in count(1):
            if ceiling * prod(adjustment(i, b) for i in free) > 1:
                break
        boxes.add(tuple(e or b for e in es))
        for i in free:
            for e in range(1, b):
                visit(es[:i] + (e,) + es[i + 1:], ceiling * adjustment(i, e))
    visit((0, 0, 0), saturation)
    return sorted(a for a in boxes
                  if not any(a != b and all(x >= y for x, y in zip(a, b))
                             for b in boxes))


def target(m, ps, es):
    return ((2*m-6) * prod(sum(p**i for i in range(e+1)) for p, e in zip(ps, es))
            - 2*m * prod(p**e for p, e in zip(ps, es)))


def reachable(m, ps, es, t):
    assert t > 0
    mask = (1 << (t + 1)) - 1
    top = prod(p**e for p, e in zip(ps, es))
    bits = 1
    for v in product(*(range(e + 1) for e in es)):
        w = prod(p**i for p, i in zip(ps, v))
        # No retained bit can shift by more than t; avoid large allocations.
        a = range(min(m - 6, t//w) + 1)
        b = range(m, min(2*m-6, t//w) + 1) if w != top else ()
        prior = bits
        bits = 0
        for j in (*a, *b):
            bits |= prior << (j*w)
        bits &= mask
    return (bits >> t) == 1


support_count = corner_count = 0
for m in range(9, 33, 2):
    for ps, sat in supports(m):
        support_count += 1
        found = minimal(ps, sat)
        print(m, ps, "corners", found, flush=True)
        for es in found:
            t = target(m, ps, es)
            assert reachable(m, ps, es, t), (m, ps, es, t)
            corner_count += 1
assert (support_count, corner_count) == (10, 19)
print(support_count, "saturated supports,", corner_count, "exact positive excesses represented")

# Independently check the three symbolic identities. Each side has degree
# at most 6 in m and the bases are affine, so seven distinct points suffice.
for m in range(33, 40):
    p, q, r = ps = (m-4, m-2, m+2)
    pairs = [
        ((1,2,2), 2+3*r*r+q*r*r+3*q*q+17*q*q*r+p*r+25*p*q+2*p*q*r,
            20*m**3-8*m*m-232*m+378),
        ((2,1,2), r+r*r+3*q*r*r+p+p*r+8*p*r*r+16*p*q*r+26*p*p+p*p*r,
            28*m**3-36*m*m-376*m+546),
        ((2,2,1), 2+4*q*q*r+4*p*r+3*p*q*r+27*p*q*q+10*p*p*q,
            44*m**3-332*m*m+824*m-702),
    ]
    for es, packets, polynomial in pairs:
        assert target(m, ps, es) == packets == polynomial > 0
print("three large-m identities reproduced exactly")

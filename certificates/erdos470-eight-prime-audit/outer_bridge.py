"""Exact integer coordinates for the exceptional eleven-factor central interval."""
from itertools import product
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def first_primes(start, count):
    found = []
    while len(found) < count:
        if prime(start):
            found.append(start)
        start += 1
    return found


def union_intervals(intervals):
    merged = []
    for low, high in sorted(intervals):
        if merged and low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


def profile(divisors):
    sums = [(0, 0)]
    total = gap = 0
    for d in divisors:
        gap = max(gap, d - total)
        total += d
        sums = union_intervals(sums + [(a + d, b + d) for a, b in sums])
    return sums, gap


def check():
    base = (3, 5, 7, 11, 547, 1291)
    m, s = prod(base), prod(p + 1 for p in base)
    t = s - m
    assert (m, t, s) == (815634435, m - 6, 2 * m - 6)
    ds = sorted(prod(v) for v in product(*[(1, p) for p in base]))
    p = ds[:-1]
    assert profile(p) == ([(0, 1), (3, t - 3), (t - 1, t)], 2)
    intervals, gap = profile(ds)
    holes = [h for (_, b), (a, _) in zip(intervals, intervals[1:]) for h in range(b+1, a)]
    assert intervals[0][0] == 0 and intervals[-1][1] == s and gap == 6
    assert holes == [2, m-8, m-5, m-4, m-3, m-2, m-1, m+2, 2*m-8]
    assert all(h % 36 not in (6, 30) for h in holes)
    first = first_primes(m-10, 3)
    assert first == [m-4, m+26, m+62]
    xlo, xhi = first[0], (10 * m - 1) // 6
    high_primes = first_primes(s-22, 4)
    assert s*(xlo+1)*prod(q+1 for q in high_primes) <= 2*m*xlo*prod(high_primes)
    yhi = s - 23
    assert prime(yhi)
    # Below x there are at most nine missing residues. One of these ten
    # shifts admits a representative in [0,x-1] without any extra multiple.
    digits, _ = profile([1, 3, 5, 7])
    assert all(any(a <= c <= b for a,b in digits) for c in (0,1,3,4,5,6,7,8,9,10))
    # This direct choice of the representative yields the sharper L=10y+3x.
    max_margin = 10*yhi + 3*xhi
    delta_hi = 2*max_margin - 1
    for x, y in product((xlo, xhi), (first[1], yhi)):
        margin = 10*y + 3*x
        delta = 2*margin - 1
        upper = (t-2)*x - 1
        seed = s + t*x + 16*y
        assert 2*upper+1 >= seed
        assert x <= s and y <= s+x
        assert x <= s  # y>=x implies 2*x <= s+y
        assert 7*y <= s+t*x
        assert 2*y <= s+t*x-delta
        assert m*x <= s+t*(x+y)-delta
        assert m*y <= s+t*(x+y)-delta
        assert 2*x*y <= s*(1+x+y)-delta
    # At descendants, C/v >= 6/7, hence B >= v/4. Uniformly
    # sigma(v)/v >= s/m and delta/v <= delta_hi/(m*xlo*first[1]).
    assert 7*((s-m)*xlo*first[1]-delta_hi) >= 6*m*xlo*first[1]
    assert 4*13 > 6*7
    # The absolute deficiency increases separately in each coordinate once
    # the corresponding shorter prefix is deficient. Certify this at minima.
    for n in (1, 2, 3):
        smallest = first[:n]
        deficiency = 2*m*prod(smallest)-s*prod(v+1 for v in smallest)
        assert deficiency >= 30
    # 26 generators cover the small residual window by coarse shifted intervals.
    # [0,S], x+[0,S], y+[0,S], (x+y)+[0,S], 3x+[0,S] connect.
    assert yhi < s and xhi < s and yhi <= 2*xlo
    assert 24*xlo >= 10*yhi + 3*xlo
    print('core', m, 'holes', holes)
    print('outer upper bounds on first two primes', xhi, yhi)
    print('all surviving excesses < 10y+3x <=', max_margin)
    print('possible offsets from 0,x,y,x+y,3x,...,24x:', 26*9)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()

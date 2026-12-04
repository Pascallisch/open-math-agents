"""Direct subset-sum and interval-union tests for proper divisor layers."""
from functools import lru_cache
from math import isqrt


@lru_cache(maxsize=4096)
def proper(n):
    small, large = [], []
    for d in range(1, isqrt(n)+1):
        if n%d == 0:
            small.append(d)
            if d*d != n:
                large.append(n//d)
    return (small+large[::-1])[:-1]


def bits(coins):
    sums = 1
    for v in coins:
        sums |= sums << v
    return sums


def covers(sums, low, high):
    assert 0 <= low <= high
    mask = (1 << (high-low+1))-1
    return ((sums >> low) & mask) == mask


def merged(coins):
    runs = [(0,0)]
    for d in reversed(coins):
        candidates = sorted(runs+[(a+d,b+d) for a,b in runs])
        runs = []
        for a,b in candidates:
            if runs and a <= runs[-1][1]+1:
                left,right = runs[-1]
                runs[-1] = (left, max(right,b))
            else:
                runs.append((a,b))
    return runs


def verify_seed():
    coins = proper(1365)
    assert sum(coins) == 1323 and 2*659 == sum(coins)-5
    assert covers(bits(coins), 3, 1320)
    assert any(a<=3 and b>=1320 for a,b in merged(coins))
    for n,omission in [(4095,[455,91]), (6825,[75,65,39,25,21,13]), (9555,[35,7])]:
        ds = proper(n)
        assert len(set(omission)) == len(omission) and set(omission) <= set(ds)
        assert sum(ds) - sum(omission) == n
    coefficients = [13,105,39,65,91,195,273,455]
    width = 103
    margins = []
    for coin in coefficients:
        margins.append(width-coin)
        width += coin
    assert min(margins)*13 >= 21 and width == 13*103
    for e in range(1,3):
        h = 105*13**e
        assert sum(proper(h)) == 103*13**e-16
        assert covers(bits(proper(h)),3,sum(proper(h))-3)
        assert set(proper(13*h)) - set(proper(h)) == {c*13**e for c in coefficients}
    print("h=1365 proper seed g=3, exact interval [3,1320]; induction coefficient margins",margins)


def verify_lifts():
    checked = {}
    primes = [3,5,7,11,13,17,19,23,29,31]
    for h in range(3,800,2):
        ds = proper(h)
        s = sum(ds)
        half = s//2
        missing = (~bits(ds)) & ((1<<(half+1))-1)
        g = max(1,missing.bit_length())
        if 2*g > s:
            continue
        subtotal = 0
        gap = 0
        for coin in ds:
            gap = max(gap, coin-subtotal)
            subtotal += coin
        assert 1 <= gap <= g
        for p in primes:
            if h%p==0 or p*gap>s-2*g+1 or h>(p+1)*s-2*g+1:
                continue
            n = h
            for a in range(1,6):
                n *= p
                if n > 150000:
                    break
                dv = proper(n)
                assert covers(bits(dv),g,sum(dv)-g)
                checked[a] = checked.get(a,0)+1
    assert checked.get(2,0) and checked.get(3,0)
    print("directly checked prime-power lifts by exponent",checked)


if __name__ == "__main__":
    verify_seed()
    verify_lifts()

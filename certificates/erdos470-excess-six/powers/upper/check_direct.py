"""Exclude large solutions independently by bounding r and directly recovering s."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt

from sympy import primerange

A = 21_685_120
B = 21_686_049
M = 3*B


def odd_r_to_check(p, q, threshold, coefficient_a=A, coefficient_b=B):
    """All possible odd r under the joint size, ordering and positivity constraints."""
    base = 3*coefficient_b*p*q
    a = coefficient_b*p*q
    b = coefficient_a*(p+1)*(q+1)
    d = a-b
    assert d > 0
    target = a*b-d
    low = max(q+1, b//d+1)
    high = (b + isqrt(target-1))//d
    if low > high:
        return range(0)
    s_min = -(-threshold//(base*high))
    if d*s_min > b:
        x_max = target//(d*s_min-b)
        high = min(high, (b+x_max)//d)
    return range(low | 1, high+1, 2)


def controls():
    p, q, r, s = 5, 7, 17, 23
    k = (p+1)*(q+1)*(r+1)*(s+1)
    u = p*q*r*s
    alpha = pow(k, -1, u)
    beta = (alpha*k-1)//u
    assert alpha*k-beta*u == 1
    threshold = 3*beta*u
    assert r in odd_r_to_check(p, q, threshold, alpha, beta)
    b = alpha*(p+1)*(q+1)
    d = beta*p*q-b
    assert divmod(b*(r+1)-1, d*r-b) == (s, 0)


def run(exponent):
    threshold = 10**exponent
    counts = Counter()
    assert A//(B-A) == 23_342
    assert not any(gcd(p+1,B)==1 for p in primerange(23_343, 23_371))
    assert A*(100_000+1)**4 < B*100_000**4
    for p in primerange(23_371, 100_001):
        if gcd(p+1, B) != 1:
            continue
        h = A*(p+1)
        gap = B*p-h
        lower = max(p, h//gap) + 1
        upper = (3*h + 4*h//p)//gap
        if lower > upper:
            continue
        todo = [(lower, upper)]
        while todo:
            low, high = todo.pop()
            b0 = h*(low+1)
            d0 = gap*low-h
            assert d0 > 0
            z = -(-b0//d0)
            max_n = M*p*high*(2*z+1)*(h*(high+1)+1)*(z+1)
            if max_n < threshold:
                continue
            if high-low > 2047:
                mid = (low+high)//2
                todo.extend(((low, mid), (mid+1, high)))
                continue
            counts["integer q windows"] += 1
            for q in primerange(low, high+1):
                if gcd(q+1, B) != 1:
                    continue
                choices = odd_r_to_check(p, q, threshold)
                if not choices:
                    continue
                counts["q with direct tests"] += 1
                counts["direct odd r"] += len(choices)
                b = h*(q+1)
                d = gap*q-h
                for r in choices:
                    s, rem = divmod(b*(r+1)-1, d*r-b)
                    if not rem and s > r and s % 2 and M*p*q*r*s >= threshold:
                        raise AssertionError(("ordered integer roots",p,q,r,s))
    print("Threshold", threshold, "counts", dict(counts), "ordered odd completions", 0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("exponent", type=int)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Enable assertions")
    controls()
    run(args.exponent)

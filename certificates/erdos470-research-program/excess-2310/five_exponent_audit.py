"""Independently test excess 2310 at three large prime bases and all five exponents."""
from bisect import bisect_left, bisect_right
from functools import cache
from math import gcd, isqrt, prod


def primes_to(limit):
    active = bytearray(b"\x01") * (limit + 1)
    active[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if active[p]:
            active[p*p::p] = bytes((limit - p*p) // p + 1)
    return [n for n, yes in enumerate(active) if yes]


@cache
def term(p, e):
    x = p ** e
    return x, (p*x - 1) // (p - 1)


def solve(a, b, shift, bases):
    """b sigma = a n + shift. Grow open exponents together, partition at first low one."""
    result = []

    def inspect(a, b, opens, fixed):
        if not opens:
            if b == a + shift:
                result.append(fixed)
            return
        if b * prod(p for p, _ in opens) <= a * prod(p-1 for p, _ in opens):
            return
        floor = []
        high = 0
        while True:
            floor = [(p, max(e, high)) for p, e in opens]
            x = a * prod(term(p,e)[0] for p,e in floor)
            y = b * prod(term(p,e)[1] for p,e in floor)
            if y >= x + shift:
                if y == x + shift:
                    result.append(fixed + tuple(floor))
                break
            high = max(high+1, min(e for _, e in opens)+1)
        # At a solution at least one exponent must fall below its tested floor.
        for i, ((p, low), (_, boundary)) in enumerate(zip(opens, floor)):
            for e in range(low, boundary):
                power, sigma = term(p, e)
                inspect(a*power, b*sigma, floor[:i]+opens[i+1:], fixed+((p,e),))

    inspect(a, b, [(p,1) for p in bases], ())
    return {tuple(sorted(hit)) for hit in result}


def main():
    a, b, shift = 385, 384, 385
    small = (1153, 1163)
    first = (2311, 2333)
    # Above the chosen r ceiling even all four smallest saturated factors are insufficient.
    limit = 90000
    assert b * prod(small + first) * limit < a * prod(p-1 for p in small + first) * (limit-1)
    primes = [p for p in primes_to(limit) if p > 2310]
    assert tuple(primes[:2]) == first
    au = a * prod(p-1 for p in small)
    bu = b * prod(small)
    al = a * prod(small)
    bl = b * prod(p+1 for p in small)
    checked = 0
    max_r = 0
    for j, q in enumerate(primes[1:], 1):
        if bu*first[0]*q*q <= au*(first[0]-1)*(q-1)**2:
            break
        for p in primes[:j]:
            top = au*(p-1)*(q-1)
            diff = top - bu*p*q
            floor_b = bl*(p+1)*(q+1)
            floor_d = al*p*q-floor_b
            assert diff > 0 and floor_d > 0
            high = (top-1)//diff
            low = max(q+1, -((shift-floor_b)//floor_d))
            if high < low:
                break_if_empty = bu*p*q*q <= top*(q-1)
                if break_if_empty:
                    break
                continue
            max_r = max(max_r, high)
            for r in primes[bisect_left(primes,low):bisect_right(primes,high)]:
                checked += 1
                hits = solve(a,b,shift,small+(p,q,r))
                if hits:
                    raise RuntimeError(f"Candidate requires immediate review: {hits}")
    print("unrestricted exponents, distinct supports",checked,"largest r upper bound",max_r)
    assert (checked, max_r) == (173526, 88057)
    pf = small + (2399,2801,8191)
    for exps in [(1,1,1,1,1), (4,3,2,1,3)]:
        n = prod(term(p,e)[0] for p,e in zip(pf,exps))
        s = prod(term(p,e)[1] for p,e in zip(pf,exps))
        g = gcd(n,s)
        beta = pow(s//g,-1,n//g)
        alpha = (beta*s-g)//n
        assert tuple(zip(pf,exps)) in solve(alpha,beta,g,pf)
    print("two planted identities recovered")


if __name__ == "__main__":
    main()

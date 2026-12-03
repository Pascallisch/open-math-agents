"""Bound the last three primes and enumerate every final support for ten ordinary primes."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import count
from math import gcd, isqrt, prod
from pathlib import Path
import json

directory = Path(__file__).resolve().parent
base7 = (31, 37, 43, 67, 79, 103, 109)
limit7 = Fraction(7, 4)*prod(Fraction(p+1, p) for p in base7)


def primes(limit):
    sieve = bytearray([1])*(limit+1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p in range(31, limit+1, 6) if sieve[p] and p % 7 != 6]


def index(t, x):
    return Fraction(t*x-1, (t-1)*x)


def max_index(M, S):
    u = Fraction(7*S, 4*M)
    if u < 2:
        return u
    assert u > 2
    old = Fraction(S, M)
    j = next(i for i in count(2) if old*index(3, 3**i)*index(7, 7**max(5, i)) >= 2)
    best = Fraction(0)
    for t, z in ((3, 7), (7, 3)):
        fixed_exponents = range(2, j) if t == 3 else range(5, max(5, j), 9)
        for a in fixed_exponents:
            fixed = old*index(t, t**a)
            lim = fixed*Fraction(z, z-1)
            assert lim != 2
            if lim < 2:
                best = max(best, lim)
                continue
            exponents = count(2) if z == 3 else count(5, 9)
            for e in exponents:
                value = fixed*index(z, z**e)
                if value >= 2:
                    break
                best = max(best, value)
    return best


def next_cap(u, left):
    if not u:
        return 0
    n, d = u.numerator, u.denominator
    if left == 1:
        return n//(2*d-n)
    if left == 2:
        return (n+isqrt(2*d*n))//(2*d-n)
    low, high = 1, 7*n//(2*d-n)+1
    while high-low > 1:
        mid = (low+high)//2
        if n*(mid+1)**left > 2*d*mid**left:
            low = mid
        else:
            high = mid
    return low


def exponents(M, S, excess, minimum=5, stride=9):
    C = 21*S-24*M
    if C <= 0:
        return
    F = 21*S*S-C*(S-12*excess)
    Y, step = 7**minimum, 7**stride
    while C*Y <= 3*S+F:
        if C*Y > 3*S:
            X, rem = divmod(7*S*Y-S+12*excess, C*Y-3*S)
            yield Y, X, rem
        Y *= step


def prepare():
    lim = next_cap(limit7, 3)
    small = primes(lim)
    rows = []
    counts = Counter()
    def visit(M, S, fs, start):
        if len(fs) == 8:
            cap = next_cap(max_index(M, S), 2)
            if cap <= fs[-1]:
                return
            counts['eight'] += 1
            counts['max_r'] = max(counts['max_r'], cap)
            for r in primes(cap):
                if r <= fs[-1] or S % r == 0 or gcd(r+1, M) != 1:
                    continue
                B, V = M*r, S*(r+1)
                last_limit = next_cap(max_index(B, V), 1)
                if last_limit > r:
                    rows.append((B, V, fs+(r,), last_limit))
            return
        for j in range(start, len(small)):
            p = small[j]
            left = 10-len(fs)
            if 7*S*(p+1)**left <= 8*M*p**left:
                break
            if S % p and gcd(p+1, M) == 1:
                visit(M*p, S*(p+1), fs+(p,), j+1)
    visit(1, 1, (), 0)
    return lim, rows, counts


def main():
    flag = directory/'ALERT.json'
    if flag.exists() or not __debug__:
        raise SystemExit('Inspect alerts and enable assertions.')
    for x, y, m, s in ((9, 49, 55, 72), (27, 49, 5, 6)):
        excess = ((3*x-1)//2)*((7*y-1)//6)*s-2*x*y*m
        assert (y, x, 0) in exponents(m, s, excess, 2, 1)
    upper, rows, ct = prepare()
    hi = max(row[3] for row in rows)
    primes_q = primes(hi)
    for M, S, fs, cap in rows:
        lo = bisect_right(primes_q, fs[-1])
        end = bisect_right(primes_q, cap)
        for j in range(lo, end):
            q = primes_q[j]
            if S % q == 0 or gcd(q+1, M) != 1:
                continue
            B, V = M*q, S*(q+1)
            if 7*V <= 8*B:
                continue
            ct['ten_supports'] += 1
            for Y, X, rem in exponents(B, V, 6):
                ct['divisions'] += 1
                if rem or X < 9:
                    continue
                ct['integer_X'] += 1
                t = X
                while t % 3 == 0:
                    t //= 3
                if t == 1:
                    assert (3*X-1)*(7*Y-1)*V == 24*X*Y*B+72
                    flag.write_text(json.dumps(dict(X=str(X), Y=str(Y), primes=fs+(q,), n=str(X*Y*B)))+'\n')
                    raise ArithmeticError('Exact two-power candidate, see ALERT.json.')
    print('eighth prime cap', upper, 'eight prefixes', ct['eight'], 'ninth prime cap', ct['max_r'],
          'nine prefixes', len(rows), 'last prime cap', hi)
    print('ten-prime supports', ct['ten_supports'], 'power quotients', ct['divisions'], 'integral X at least 9', ct['integer_X'])


if __name__ == '__main__':
    main()

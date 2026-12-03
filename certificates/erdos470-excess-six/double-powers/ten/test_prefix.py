"""Independent search by separating the final deficient prefixes at their limiting index."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent
tally = Counter()


def ordinary_primes(n):
    a = bytearray([1])*(n+1)
    a[0:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if a[p]:
            for t in range(p*p, n+1, p):
                a[t] = 0
    return [p for p in range(23, n+1) if a[p] and p % 3 == 1 and (p+1) % 7]


def powers(base, maximum):
    value, step = ((9, 3) if base == 3 else (7**5, 7**9))
    while value <= maximum:
        yield value
        value *= step


def halves(M, S):
    C = 21*S-24*M
    assert C > 0
    for base, remaining, maximum in ((3, 7, 14*S//C), (7, 3, 6*S//C)):
        for x in powers(base, maximum):
            yield base, x, remaining, x*M, ((base*x-1)//(base-1))*S


def two_remaining_bound(M, S):
    if 7*S < 8*M:
        return Fraction(7*S, 4*M)
    best = Fraction(0)
    for _, _, t, m, s in halves(M, S):
        c = t*s-2*(t-1)*m
        assert c
        if c < 0:
            best = max(best, Fraction(t*s, (t-1)*m))
        else:
            for y in powers(t, (s-1)//c):
                best = max(best, Fraction((t*y-1)*s, (t-1)*y*m))
    return best


def variable_last(t, m, s, E=6, own_powers=powers):
    D = t*s-2*(t-1)*m
    assert D
    K = (t-1)*(2*m*s-E*D)
    # (Dq+ts)(s-DZ)=K, with both factors positive.
    limit = (s-1)//D if D > 0 else (K-s)//(-D)
    for Z in own_powers(t, limit):
        q, rem = divmod(t*s*Z-s-E*(t-1), s-D*Z)
        yield Z, q, rem


def save(fs, X, Y):
    M = prod(fs)
    S = prod(p+1 for p in fs)
    assert (3*X-1)*(7*Y-1)*S == 24*X*Y*M+72
    (root/'ALERT-prefix.json').write_text(json.dumps(dict(primes=fs, X=str(X), Y=str(Y), n=str(X*Y*M)))+'\n')
    raise ArithmeticError('Exact candidate, inspect ALERT-prefix.json.')


def main():
    if not __debug__ or (root/'ALERT-prefix.json').exists():
        raise SystemExit('Inspect alerts and enable assertions.')
    # The actual abundant integer 3^3 7^2 * 5 exercises the variable-last-prime identity.
    test_m, test_s = 27, 40
    test_E = 40*57*6 - 2*27*49*5
    def natural(t, top):
        v = t*t
        while v <= top:
            yield v
            v *= t
    assert (49, 5, 0) in variable_last(7, test_m, test_s, test_E, natural)
    # Repeat the envelope check by branching on the pair exclusions.
    raw = ordinary_primes(200)
    def envelope(a, b):
        fs = [p for p in raw if p not in (a, b)][:7]
        return Fraction(7, 4)*prod(Fraction(p+1, p) for p in fs)
    U = max(envelope(a, b) for a in (31, 61) for b in (37, 73))
    coarse = int(4*U/(2-U))
    low = ordinary_primes(coarse)
    negative = []
    def eight(M, S, fs):
        u = two_remaining_bound(M, S)
        if not u:
            return
        cap = int(3*u/(2-u))
        for r in ordinary_primes(cap):
            if r <= fs[-1] or u.numerator*(r+1)**2 <= 2*u.denominator*r*r:
                continue
            if gcd(S, r) != 1 or gcd(M, r+1) != 1:
                continue
            b, v, row = M*r, S*(r+1), fs+(r,)
            if 7*v < 8*b:
                qcap = 7*v//(8*b-7*v)
                if qcap > r:
                    negative.append((b, v, row, qcap))
                continue
            assert 7*v > 8*b
            tally['positive_nine'] += 1
            for base, x, t, h, s in halves(b, v):
                for z, q, rem in variable_last(t, h, s):
                    tally['terminal_divisions'] += 1
                    if rem or q <= r:
                        continue
                    tally['integral_q'] += 1
                    if q % 3 != 1 or (q+1) % 7 == 0 or gcd(q+1, b) > 1 or v % q == 0:
                        continue
                    if any(q % i == 0 for i in range(2, isqrt(q)+1)):
                        continue
                    X, Y = (x, z) if base == 3 else (z, x)
                    save(row+(q,), X, Y)
    def walk(M, S, fs, choices):
        left = 8-len(fs)
        if not left:
            eight(M, S, fs)
            return
        for j in range(len(choices)-left+1):
            p = choices[j]
            required = choices[j:j+left]
            if 7*S*prod(q+1 for q in required)*(p+1)**2 <= 8*M*prod(required)*p*p:
                break
            future = [q for q in choices[j+1:] if (q+1) % p]
            walk(M*p, S*(p+1), fs+(p,), future)
    walk(1, 1, (), low)
    qs = ordinary_primes(max(row[3] for row in negative))
    for b, v, fs, cap in negative:
        for j in range(bisect_right(qs, fs[-1]), bisect_right(qs, cap)):
            q = qs[j]
            if gcd(q, v) != 1 or gcd(b, q+1) != 1:
                continue
            M, S = b*q, v*(q+1)
            C = 21*S-24*M
            if C <= 0:
                continue
            tally['negative_full'] += 1
            F = 21*S*S-C*(S-72)
            for X in powers(3, (F+7*S)//C):
                denom = C*X-7*S
                if denom <= 0:
                    continue
                numer = 3*S*X-S+72
                if numer % 7**5:
                    continue
                tally['power_divisions_after_modulus'] += 1
                Y, rem = divmod(numer, denom)
                if rem:
                    continue
                tally['integral_Y'] += 1
                if Y in powers(7, Y):
                    save(fs+(q,), X, Y)
    print('coarse eighth prime cap', coarse, 'positive nine-prefixes', tally['positive_nine'],
          'negative nine-prefixes', len(negative), 'full supports from negative prefixes', tally['negative_full'])
    print('positive-prefix terminal quotients', tally['terminal_divisions'], 'integral q above preceding prime', tally['integral_q'],
          'negative-prefix exponent quotients after modulus', tally['power_divisions_after_modulus'], 'integral Y', tally['integral_Y'])


if __name__ == '__main__':
    main()

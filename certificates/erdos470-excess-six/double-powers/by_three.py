"""Exclude eight and nine ordinary prime factors by fixing powers of three first."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent
seven = (31, 37, 43, 67, 79, 103, 109)
upper7 = Fraction(7, 4)*prod(Fraction(p+1, p) for p in seven)


def ordinary(p):
    return (p >= 11 and p % 3 == 1 and p != 19 and (p+1) % 7 != 0
            and all(p % j for j in range(2, isqrt(p)+1)))


def final_cap(M, S):
    gap = 8*M-7*S
    if gap > 0:
        return 7*S//gap
    assert gap < 0
    C = -3*gap
    best = 0
    for fixed, other, maximum in ((3, 7, 14*S//C), (7, 3, 6*S//C)):
        x = fixed**2
        while x <= maximum:
            h = x*M
            s = ((fixed*x-1)//(fixed-1))*S
            D = other*s-2*(other-1)*h
            assert D != 0
            y = other**2
            if D < 0:
                u = Fraction(other*s, (other-1)*h)
            elif y*D < s:
                while other*y*D < s:
                    y *= other
                u = Fraction((other*y-1)*s, (other-1)*y*h)
            else:
                x *= fixed
                continue
            assert u < 2
            best = max(best, int(u/(2-u)))
            x *= fixed
    return best


def exact(M, S, excess):
    C = 21*S-24*M
    if C <= 0:
        return
    F = 21*S*S-C*(S-12*excess)
    assert F > 0
    X = 9
    while C*X <= 7*S+F:
        if C*X > 7*S:
            Y, remainder = divmod(3*S*X-S+12*excess, C*X-7*S)
            yield X, Y, remainder
        X *= 3


def search(k):
    n, d = upper7.numerator, upper7.denominator
    last_bound = n//(2*d-n) if k == 8 else (n+isqrt(2*d*n))//(2*d-n)
    small = [p for p in range(11, last_bound+1, 2) if ordinary(p)]
    tally = Counter()
    accepted = []
    exceptional = {}
    def verify(fs, M, S):
        if 7*S <= 8*M:
            return
        accepted.append(fs)
        for X, Y, rem in exact(M, S, 6):
            tally['quotients'] += 1
            if rem:
                continue
            tally['integral'] += 1
            assert (3*X-1)*(7*Y-1)*S == 24*X*Y*M + 72
            if Y >= 49:
                t = Y
                while t % 7 == 0:
                    t //= 7
                if t == 1:
                    (root/'ALERT.json').write_text(json.dumps(dict(primes=fs, X=str(X), Y=str(Y), n=str(X*Y*M)))+'\n')
                    raise ArithmeticError('An exact power pair needs independent review.')
    def walk(fs, M, S, start):
        if len(fs) == 8:
            if k == 8:
                verify(fs, M, S)
                return
            cap = final_cap(M, S)
            if cap <= fs[-1]:
                return
            if 7*S > 8*M:
                exceptional[fs] = cap
            tally['eight_prefixes'] += 1
            tally['maximum_q'] = max(tally['maximum_q'], cap)
            for q in range(fs[-1]+2, cap+1, 2):
                if ordinary(q) and S % q and gcd(q+1, M) == 1:
                    verify(fs+(q,), M*q, S*(q+1))
            return
        for j in range(start, len(small)):
            p = small[j]
            left = k-len(fs)
            if 7*S*(p+1)**left <= 8*M*p**left:
                break
            if S % p and gcd(M, p+1) == 1:
                walk(fs+(p,), M*p, S*(p+1), j+1)
    walk((), 1, 1, 0)
    lines = [' '.join(map(str, fs))+'\n' for fs in sorted(accepted)]
    print('k', k, 'first eight bound', last_bound, 'supports', len(lines), 'quotients', tally['quotients'],
          'integral other exponents before power test', tally['integral'], 'maximum last bound', tally['maximum_q'])
    print('k', k, 'ordered support SHA256', sha256(''.join(lines).encode()).hexdigest())
    if k == 9:
        print('exceptional prefixes and largest prime bounds', sorted(exceptional.items()))


if __name__ == '__main__':
    if not __debug__ or (root/'ALERT.json').exists():
        raise SystemExit('Check alerts and enable assertions.')
    assert [p for p in range(11, 110) if ordinary(p) and p not in (61, 73)] == list(seven)
    assert upper7 < 2
    for X, Y, M, S in ((9, 49, 55, 72), (27, 49, 5, 6)):
        E = ((3*X-1)//2)*((7*Y-1)//6)*S - 2*X*Y*M
        assert E > 0 and (X, Y, 0) in exact(M, S, E)
    search(8)
    search(9)

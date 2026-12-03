"""Independent counterpart using a sieve, an exponent diagonal and powers of seven."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import count
from math import gcd, isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent


def primes(bound):
    ok = bytearray([1])*(bound+1)
    ok[0:2] = bytes(2)
    for i in range(2, isqrt(bound)+1):
        if ok[i]:
            for v in range(i*i, bound+1, i):
                ok[v] = 0
    return [p for p in range(23, bound+1) if ok[p] and p % 3 == 1 and p % 7 != 6]


def index(t, e):
    x = t**e
    return Q(t*x-1, (t-1)*x)


def critical_bound(A):
    # When both exponents reach j, the shorter prefix is nondeficient.
    j = next(e for e in count(2) if index(3, e)*index(7, e)*A >= 2)
    best = Q(0)
    for t, v in ((3, 7), (7, 3)):
        for f in range(2, j):
            fixed = index(t, f)*A
            limit = fixed*Q(v, v-1)
            assert limit != 2
            if limit < 2:
                best = max(best, limit)
            else:
                for e in count(2):
                    candidate = fixed*index(v, e)
                    if candidate >= 2:
                        break
                    best = max(best, candidate)
    if not best:
        return 0
    return int(best/(2-best))


def verify_powers(M, S, E):
    # From (CY-3S)X=7SY-S+12E and X>0, the multiplier is positive.
    C = 21*S-24*M
    if C <= 0:
        return
    K = 3*S*7*S+C*(12*E-S)
    Y = 49
    while C*Y-3*S <= K:
        if C*Y > 3*S:
            X, remainder = divmod(7*S*Y-S+12*E, C*Y-3*S)
            yield Y, X, remainder
        Y *= 7


def main(k):
    # Directly cover every admissible seven-prime set by the two disjoint
    # incompatible pairs (31,61), (37,73), then let all other primes be free.
    small = primes(1000)
    values = []
    for omit1 in (31, 61):
        for omit2 in (37, 73):
            seq = [p for p in small if p not in (omit1, omit2)][:7]
            values.append(Q(7, 4)*prod(Q(p+1, p) for p in seq))
    bound = max(values)
    assert bound < 2
    limit = int((1 if k == 8 else 3)*bound/(2-bound))
    admissible = primes(limit)
    prefix_rows = []
    def visit(M, S, subset, left, choices):
        if not left:
            prefix_rows.append((M, S, subset))
            return
        # This ignores conflicts between future choices, giving a relaxed upper bound.
        if len(choices) < left:
            return
        for j in range(len(choices)-left+1):
            p = choices[j]
            first = choices[j:j+left]
            if 7*S*prod(q+1 for q in first)*(p+1)**(k-8) <= 8*M*prod(first)*p**(k-8):
                break
            future = [q for q in choices[j+1:] if (q+1) % p]
            visit(M*p, S*(p+1), subset+(p,), left-1, future)
    visit(1, 1, (), 8, admissible)
    accepted = []
    tally = Counter()
    def inspect(M, S, fs):
        if 7*S <= 8*M:
            return
        accepted.append(fs)
        for Y, X, rem in verify_powers(M, S, 6):
            tally['quotients'] += 1
            if not rem:
                tally['integral'] += 1
                assert (3*X-1)*(7*Y-1)*S == 24*X*Y*M+72
                if X >= 9:
                    test = X
                    while test % 3 == 0:
                        test //= 3
                    if test == 1:
                        (root/'ALERT-seven.json').write_text(json.dumps(dict(X=str(X), Y=str(Y), tail=fs, n=str(X*Y*M)))+'\n')
                        raise ArithmeticError('Inspect the exact power pair.')
    for M, S, subset in prefix_rows:
        if k == 8:
            inspect(M, S, subset)
            continue
        a = Q(7*S, 4*M)
        assert a != 2
        hi = int(a/(2-a)) if a < 2 else critical_bound(Q(S, M))
        if hi <= subset[-1]:
            continue
        tally['max_q'] = max(tally['max_q'], hi)
        for q in primes(hi):
            if q > subset[-1] and gcd(q*S*(q+1), M) == 1 and S % q:
                inspect(M*q, S*(q+1), subset+(q,))
    digest = sha256()
    for row in sorted(accepted):
        digest.update((' '.join(map(str, row))+'\n').encode())
    print('k', k, 'coarse bound', limit, 'supports', len(accepted), 'quotients', tally['quotients'],
          'integral other exponents before power test', tally['integral'], 'maximum last bound', tally['max_q'])
    print('k', k, 'ordered support SHA256', digest.hexdigest())


if __name__ == '__main__':
    if not __debug__ or (root/'ALERT-seven.json').exists():
        raise SystemExit('Check alerts and enable assertions.')
    for X, Y, f in ((9, 49, (5, 11)), (27, 49, (5,))):
        m = prod(f)
        divisors = [d for d in range(1, X*Y*m+1) if X*Y*m % d == 0]
        assert max(divisors) == X*Y*m
        excess = sum(divisors) - 2*X*Y*m
        assert (Y, X, 0) in verify_powers(m, prod(p+1 for p in f), excess)
    main(8)
    main(9)

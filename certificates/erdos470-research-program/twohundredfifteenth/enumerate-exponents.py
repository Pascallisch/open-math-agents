"""Exact signed-deficiency inverse on an already certified prime support."""
from fractions import Fraction as F
from math import gcd, prod


def power_in_interval(p, lo, hi, minimum):
    """Smallest p^n in the rational interval, n >= minimum, or None."""
    if lo > hi or hi < 1:
        return None
    a = minimum
    b = max(a, hi.numerator.bit_length() // (p.bit_length() - 1) + 2)
    while a < b:
        m = (a + b) // 2
        if pow(p, m) < lo:
            a = m + 1
        else:
            b = m
    z = pow(p, a)
    return (a, z) if lo <= z <= hi else None


def solve(C, sigma, primes, delta, masks=None):
    """Return sorted vectors and counters. Primality and sigma(C) are inputs.

    masks, if supplied, uses 1,2,3 for exponents 1,2,>=3; 0 is unrestricted.
    A signed deficit is d = 2N-sigma(N), negative for abundant N.
    """
    ps = tuple(primes)
    R = len(ps)
    assert C >= 1 and C <= sigma < 2*C and 2*abs(delta) <= C
    assert R and len(set(ps)) == R
    assert all(q > 2 and q % 2 and gcd(q, C) == 1 and
               (q > R if delta <= 0 else q >= 2*R+1) for q in ps)
    if masks is None:
        masks = (0,)*R
    assert len(masks) == R and set(masks) <= {0, 1, 2, 3}
    stats = dict(states=0, terminal_calls=0)
    result = []
    exps = [0]*R

    def allowed(i, e):
        return masks[i] in (0, min(e, 3))

    def rec(H, s, ids, previous):
        stats['states'] += 1
        r = len(ids)
        if r == 1:
            stats['terminal_calls'] += 1
            i, = ids
            q = ps[i]
            den = q*s-2*H*(q-1)
            assert den != 0
            v = F(s-delta*(q-1), den)
            trial = power_in_interval(q, v, v, 1)
            if trial is not None:
                e, z = trial
                if allowed(i, e) and q*z > previous:
                    assert 2*H*z-s*((q*z-1)//(q-1)) == delta
                    exps[i] = e
                    result.append(tuple(exps))
                    exps[i] = 0
            return
        B = F(s,H)*prod(F(ps[i], ps[i]-1) for i in ids)
        gap = B-2
        if gap <= 0:
            return
        eps = F(abs(delta),H)
        A = B-eps if delta > 0 else B
        Z = r*B+eps if delta < 0 else r*B
        lo, hi = A/gap, Z/gap
        for i in ids:
            q = ps[i]
            assert hi < lo*q
            trial = power_in_interval(q, lo, hi, 2)
            if trial is None:
                continue
            n, z = trial
            if not allowed(i, n-1) or z <= previous:
                continue
            exps[i] = n-1
            rec(H*(z//q), s*((z-1)//(q-1)), tuple(j for j in ids if j != i), z)
            exps[i] = 0

    rec(C, sigma, tuple(range(R)), 0)
    assert len(set(result)) == len(result)
    return sorted(result), stats

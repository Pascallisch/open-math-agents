"""Exact certificate for the necessary small-prime prefixes of a dominant 3-block."""
from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def geometric(q, b):
    return (q**(b + 1) - 1) // (q - 1)


def roughness_certificate(alpha, beta, z, lower):
    # A certificate at a frozen prefix controls every later height and rank.
    for h in range(1, 8):
        if (lower + 1)**h * alpha > z**(2**h):
            continue
        if lower + 1 > z**(2**(h-1)):
            continue
        start = z**(2**h)
        if Fraction(lower, lower-1)**h * Fraction(start-1, start-3) < Fraction(beta, alpha):
            return h
    return None


def data(q, b):
    alpha, beta = 3 * geometric(q,b), 4*q**b
    g = gcd(alpha, beta)
    return alpha//g, beta//g, 3**(b+1)


def first_tail(q,b):
    alpha, beta, z = data(q,b)
    if alpha < z:
        return [], 0, 0
    for lower in range(11, 102):
        h = roughness_certificate(alpha, beta, z, lower)
        if h:
            return [r for r in range(11, lower) if prime(r)], lower, h
    raise AssertionError((q,b))


def resolve_height(q,b,r):
    # Return either a finite list or the first height with no monotone cutoff.
    alpha, beta, z = data(q,b)
    possible = []
    for c in range(1, 100):
        s = geometric(r,c)
        n, d = alpha*s, beta*r**c
        if r < z and alpha*r**(c+1) < (r-1)*z**(c+1):
            return possible, None
        if n>d and n < (n-d)*z**(c+1):
            return possible, None  # n/(n-d) decreases with c
        if n // gcd(n,d) >= z**(c+1):
            possible.append(c)
        if r >= z and alpha*r <= beta*(r-1) and c==1:
            return [], 1  # under threshold even at saturation; no coverage above this point
    raise AssertionError((q,b,r))



# Reduced two-prime prefixes after the two analytic height reductions.
FINAL = {(5,1,17,1):22, (5,2,17,1):66, (5,2,17,2):83,
         (5,2,19,2):55, (5,2,23,2):36, (5,2,23,4):37,
         (5,2,23,6):37, (7,2,13,2):19}


def verify():
    assert roughness_certificate(3,4,3,11) == 3
    for q, b, lower, margin in ((5,4,19,Fraction(16,15)), (7,7,11,Fraction(8,7))):
        z = 3**(b+1)
        assert Fraction(3*q, q-1)*q**b*(lower+1) < z*z
        assert lower+1 <= z and q < 9
        assert Fraction(lower,lower-1)*Fraction(z*z-1,z*z-3) < margin

    finite = set()
    unbounded = set()
    for q, last in ((5,3),(7,6)):
        for b in range(1,last+1):
            primes, lower, h = first_tail(q,b)
            rows=[]
            for r in primes:
                kept, open_from = resolve_height(q,b,r)
                if kept or open_from:
                    rows.append((r, kept, open_from))
                finite.update((q,b,r,c) for c in kept)
                if open_from:
                    assert open_from == 1
                    unbounded.add((q,b,r))
            print(q,b,'roughness cutoff',lower,'virtual blocks',h,'possible rows',rows)
    assert unbounded == {(5,1,r) for r in (11,13,17,19)}

    for q,b,r in sorted(unbounded):
        lower = 401 if r==11 else 127
        margin = Fraction(100,99) if r==11 else Fraction(40,39)
        zmin = 9**2
        # For all c>=1: A <= 9*(r+1)^c; Z = 9^(c+1).
        assert 9*(r+1)*(lower+1)**3 < zmin**8
        assert lower+1 <= zmin**4 and r+1 < 9**8
        start=zmin**8
        assert Fraction(lower,lower-1)**3*Fraction(start-1,start-3) < margin
        assert Fraction(10*(r-1),9*r) >= margin
        # If s<lower, every height e is controlled for c>=2.
        assert 9*geometric(r,2)*lower < 9**6
        assert r+1 < 9**2 and lower < 9**3
        a=Fraction(9*(r+1),10*r).numerator
        if a>=81:
            finite.add((q,b,r,1))
    assert finite==set(FINAL)
    for (q,b,r,c), lower in FINAL.items():
        a,beta,z=data(q,b)
        ratio=Fraction(a*geometric(r,c),beta*r**c)
        z=z**(c+1)
        assert ratio<1 and roughness_certificate(ratio.numerator,ratio.denominator,z,lower)==1
        assert ratio.numerator*(lower+1)<=z*z and lower+1<=z
        print('closed',q,b,r,c,ratio,z,lower)
    print('Every terminal prefix closed. Sharp control 945=3^3*35: 3+1=tau(35).')


if __name__=='__main__':
    verify()

"""Three independent rational product certificates for the scout's excess-nine bound."""
from fractions import Fraction
from math import gcd, isqrt, prod


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


cap = 10**45
forbidden = prod(q for q in range(3, 4001) if prime(q) and (q == 3 or q % 8 in (5,7)))


def certify(required, absent, t):
    upper = Fraction(1)
    used = []
    # For every p >= 200, (p/(p-1))**t/p**2 <= 1 by monotonicity.
    assert 200**t < 200**2 * 199**t
    for p in range(5,200):
        if not prime(p) or p in absent:
            continue
        power = p*p
        while power <= cap:
            block_sigma = (p*power-1)//(p-1)
            if gcd(block_sigma, forbidden*prod(required)) == 1 and block_sigma%8 in (1,3):
                break
            power *= p*p
        if power > cap:
            assert p not in required
            continue
        factor = Fraction(p,p-1)**t / power
        if factor > 1 or p in required:
            upper *= factor
            used.append((p,power))
    assert upper*cap < 2**t
    print(f'required={required}, absent={absent}, t={t}: exact product passes. Blocks {used}')


certify((71,), (), 403)
certify((31,), (71,), 403)
certify((), (31,71), 639)

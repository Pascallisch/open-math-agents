"""Verify a split-output, coprime-index abundant control at singleton kernel 67."""
from math import gcd, isqrt, prod
from fractions import Fraction

bases = [
    41, 83, 89, 97, 103, 131, 157, 167, 197, 199, 223, 227, 239,
    281, 283, 293, 311, 353, 383, 463, 467, 509, 577, 631, 691, 701,
    761, 773, 827, 859, 883, 1009, 1039, 1051, 1091, 1151, 1163,
    1181, 1217, 1223, 1249, 1307, 1321, 1373, 1429, 1447, 1483,
    1487, 1489, 1531, 1609, 1627, 1657, 1741, 1847, 1867, 1879,
    1931, 1951, 1987, 2113,
]

def prime_factors(n):
    factors = set()
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            factors.add(p)
            while n % p == 0:
                n //= p
        if p * p > n:
            break
    if n > 1:
        factors.add(n)
    return factors

def verify(bases):
    assert 67 not in bases and len(bases) == len(set(bases))
    assert all(prime_factors(p) == {p} for p in [67, *bases])
    t = 67 * prod(p*p for p in bases)
    s = 68 * prod(p*p+p+1 for p in bases)
    outputs = {2,17}
    for p in bases:
        outputs.update(prime_factors(p*p+p+1))
    assert all(pow(-5159,(ell-1)//2,ell) == 1 for ell in outputs if ell != 2)
    assert gcd(t, s) == gcd(t, 1155) == 1
    return t, s

if __name__ == "__main__":
    t, s = verify(bases)
    assert Fraction(s,t) > Fraction(77,64)
    excess = 6*(64*s - 77*t)
    assert excess > 6
    print("square bases:", len(bases), "largest:", max(bases))
    print("cofactor index:", float(Fraction(s,t)), "excess digits:", len(str(excess)))
    print("signed equation residual mod 5,7,11,81,512:", [(64*s-77*t-1)%m for m in (5,7,11,81,512)])

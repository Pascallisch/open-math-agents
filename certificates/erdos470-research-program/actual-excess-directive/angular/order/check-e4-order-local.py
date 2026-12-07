"""Direct primality, exact divisibility and deficiency checks for the two-block control."""
import json
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path

data = json.loads(Path(__file__).with_name("e4-order-local.json").read_text())
proved = set()


def certify_prime(n):
    if n in proved:
        return
    if n < 10000:
        assert n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))
    else:
        row = data["certificates"][str(n)]
        factors = {int(l): e for l, e in row["factors"].items()}
        assert prod(l**e for l, e in factors.items()) == n - 1
        for l in factors:
            certify_prime(l)
            a = row["witnesses"][str(l)]
            assert pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // l, n) - 1, n) == 1
    proved.add(n)


def exact_power(n, p, a):
    return n % p**a == 0 and n % p**(a+1) != 0


p, q, r, ell = (data[k] for k in ("p", "q", "r", "output"))
for prime in (p, q, r, 17, ell):
    certify_prime(prime)
assert p == data["residue"] + data["index"] * data["modulus"]
assert gcd(data["residue"], data["modulus"]) == 1
h, u = p*p - p + 1, (p - 1)**2 + 1
assert p % 96 == q % 96 == r % 96 == 1
assert exact_power(h, q, 1) and exact_power(h, r, 4)
assert (q+1)//2 == 17**2 and sum(r**j for j in range(5)) == ell
assert exact_power(u, 17, 2) and exact_power(u, ell, 1)
assert (17-1) % 16 == 0 and (17-1) % 32 != 0
assert pow(q, 1, 17) == 16 and pow(r, 8, 17) == 16
assert pow(h, 2, 17) == 16 and h % 17 == q*pow(r, 4, 17) % 17
assert pow(h, 2, ell) == ell-1 and ell % 8 == 5
assert pow(q, (ell-1)//2, ell) == ell-1
assert pow(h * pow(q,-1,ell) % ell, (ell-1)//4, ell) == 1
# The unmarked cofactor needs no factorization for this upper bound.
rem = h // (q*r**4)
assert rem < 50000**12 and all(rem % d for d in range(2, 50001))
index_bound = Fraction(q, q-1)*Fraction(r, r-1)*Fraction(50000,49999)**12
assert index_bound * Fraction(p,p-1) < 2
print("p =", p, "q =", q, "r =", r, "Euler output 17^2, other output", ell)
print("q and r^4 are full blocks; the two marked odd outputs divide the prescribed target exactly.")
print("At 17 the r-block has base order 16; at the other output the Euler base is a nonresidue.")
print("All remaining prime bases exceed 50000; the full number is deficient.")

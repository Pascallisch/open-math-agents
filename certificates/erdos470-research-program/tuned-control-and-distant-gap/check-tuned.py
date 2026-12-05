"""Prove the tuned control's arithmetic, primality, and semiperfection."""
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name("abundance-control.py")))
q = 8127131534490562204311272632123913
cyclotomic = 66050266978910920276334040396709612395692685066840057186586018555483
certificates = {
    87385973: (464819,),
    31978197731567: (87385973,),
    345456427: (8225153,),
    8290954249: (345456427,),
    q: (31978197731567, 8290954249),
    cyclotomic: (q, 2),
}

def prove_prime(n):
    if n not in certificates:
        assert 2 <= n < 10**7
        assert all(n % d for d in range(2, isqrt(n) + 1))
        return
    factors = certificates[n]
    assert len(factors) == len(set(factors))
    assert (n-1) % prod(factors) == 0 and prod(factors)**2 > n
    assert pow(2, n-1, n) == 1
    for p in factors:
        prove_prime(p)
        assert gcd(pow(2, (n-1)//p, n)-1, n) == 1

def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

prove_prime(cyclotomic)
assert cyclotomic == q*q+q+1
assert pow(-5159, (cyclotomic-1)//2, cyclotomic) == 1
prefix = old["bases"] + [2129]
T, S = old["verify"](prefix)
assert gcd(q, T*S*1155) == gcd(cyclotomic,T) == 1
t, sigma = T*q*q, S*cyclotomic
x = prod(prefix)*q
assert t == 67*x*x and gcd(t, sigma) == 1
assert gcd(t,1155) == 1
assert valuation(77*t+1,3) == valuation(sigma,3) == 31
assert (77*x*x-1) % 68 == 0
modulus = 3**32*5*7*11*512*13*19*31*67*83*97
residual = 64*sigma-77*t-1
assert residual > 0 and residual % modulus == 0
print("Exact valuation at 3:", valuation(sigma,3))
print("Number of square bases:", len(prefix)+1, "target modulus:", modulus)
print("Positive residual digits:", len(str(residual)))

# At the modest first prefix, verify the centered interval independently.
seed = 231*67*41**2
divisors = [d for d in range(1, isqrt(seed)+1) if seed%d==0]
proper = sorted((set(divisors) | {seed//d for d in divisors}) - {seed})
s = sum(proper)
bits = 1
for d in proper:
    bits |= bits << d
g = 98
wanted = ((1 << (s-g+1))-1) ^ ((1 << g)-1)
assert bits & wanted == wanted
assert (seed,s)==(26016837,18974139)
# The interval propagation lemma applies to every remaining old square base.
# All later primes are at most 2113 in the semiperfect divisor, and the
# initial s(H)/H is a lower bound that persists by multiplicativity.
for p in old["bases"][1:]:
    assert p*g <= s-2*g+1
    assert (p+1)*s >= seed+2*g-1
base_t,base_sigma = old["verify"](old["bases"])
assert seed < 231*base_t and 231*base_t % seed == 0
base_excess = 6*(64*base_sigma-77*base_t)
assert g <= base_excess <= (384*base_sigma-231*base_t)-g
assert Fraction(s,seed) > Fraction(1,2)
print("Explicit interval seed:", seed, "cutoff:", g)
print("The old abundant divisor is semiperfect, hence so is the tuned control.")

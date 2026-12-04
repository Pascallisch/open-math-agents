"""Replay complete Lucas primality certificates and Violette's divisor-sum identity."""
from functools import cache
from math import gcd, prod
from pathlib import Path
import json

certs = json.loads(Path(__file__).with_name("violette-primes.json").read_text())

@cache
def prove(p):
    if p == 2:
        return
    row = certs[str(p)]
    base = row["base"]
    factors = [(int(q), exponent) for q, exponent in row["factors"].items()]
    assert all(2 <= q < p and exponent > 0 for q, exponent in factors)
    assert prod(q**exponent for q, exponent in factors) == p - 1
    assert pow(base, p-1, p) == 1
    for q, _ in factors:
        prove(q)
        assert gcd(pow(base, (p-1)//q, p) - 1, p) == 1

powers = {3: 16, 129140227: 1, 256572153302107: 1, 225205396855537107298933866373: 1}
for p in powers:
    prove(p)
h = prod(p**a for p, a in powers.items())
sigma = prod((p**(a+1)-1)//(p-1) for p, a in powers.items())
assert h == 321210648228113097833688328004214356646685508531160153551637
assert 2*sigma == 3*h + 1
# The shared prime prevents multiplicativity at 3h.
sigma3h = sigma // ((3**17-1)//2) * ((3**18-1)//2)
assert sigma3h < 2*(3*h)
print("Certified prime powers", list(powers.items()))
print("2 sigma(h) - 3h =", 2*sigma-3*h)
print("sigma(3h) - 6h =", sigma3h-6*h)

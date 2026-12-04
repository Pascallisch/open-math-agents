"""Independent omission decoding and a finer, exact-integer check of the cardinality bound."""

from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
import json


here = Path(__file__).resolve().parent
cert = json.loads((here/"omissions.json").read_text())
ps = [n for n in range(101,11412,2) if all(n%d for d in range(3,isqrt(n)+1,2))]
assert (cert["first_prime"],cert["last_prime"],cert["core_prime_count"]) == (101,11411,16)
assert len(ps) == 1352 and len(cert["rows"]) == len(ps)-16
n,s = prod(ps),prod(p+1 for p in ps)
h = prod(ps[:16])
assert len(bin(n))-2 == 16137 and 10**4857 <= n < 10**4858
assert s>2*n and all(s*p < (p+1)*2*n for p in ps)

# Each row contains distinct proper divisors of h. Its multiplier is a different
# prefix of the primes coprime to h, which separates the different rows.
last = cert["terminal_core_divisors"]
assert len(last) == len(set(last)) and all(0<d<h and h%d==0 for d in last)
omitted = sum(last)
number = len(last)
for p, row in zip(reversed(ps[16:]),reversed(cert["rows"])):
    assert len(row) == len(set(row)) and all(0<d<h and h%d==0 for d in row)
    number += len(row)
    omitted = p*omitted + sum(row)
assert omitted == s-2*n
print("Decoded",number,"distinct proper divisors. Omitting them leaves an exact sum of N.")

# Regroup by doubled bin precision. Coefficients of the low-weight mass
# polynomial use the exact common denominator equal to the processed product.
# All 1352 input primes are odd, so a log weight never lies at an integer.
scale = 128
limit = 7460
by_mass = [1]+[0]*(limit-1)
by_count = [1]+[0]*limit
filled_mass = filled_count = 0
for p in reversed(ps):
    upper_weight = (p**scale).bit_length()
    low = upper_weight-1
    new_mass = min(limit-1,filled_mass+low)
    for j in range(new_mass,-1,-1):
        by_mass[j] = p*by_mass[j] + (by_mass[j-low] if j >= low else 0)
    filled_mass = new_mass
    filled_count = min(limit,filled_count+upper_weight)
    for j in range(filled_count,upper_weight-1,-1):
        by_count[j] += by_count[j-upper_weight]
X = 350271203684545193
assert X**scale <= 2**limit < (X+1)**scale
low_mass = sum(by_mass)
small = sum(by_count)-1
numerator = X*(2*n-low_mass) + n*small
bound = -((-numerator)//n)
assert bound >= 17078538735321
print("Exact mass and finer bins give the independent lower bound",bound)
print("Certificate SHA-256",sha256((here/"omissions.json").read_bytes()).hexdigest())

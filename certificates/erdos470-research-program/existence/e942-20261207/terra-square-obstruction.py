"""Independent replay: one-square completion of the Max handoff prefix.

The modular obstruction is conditional only on gcd(r,G)=1, which is required
for the displayed factorization of sigma(G*r*r).  CRT representative is not
claimed prime; primality is unnecessary to the obstruction.
"""
import json
from math import gcd, prod
from pathlib import Path
from sympy import sqrt_mod
from sympy.ntheory.modular import crt

j = json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z = 2**607-1
v = 317**4*631*22171*z
d = 157*105*v
y = 178
t = d*y*y-1
w = prod(p for p, _ in j['compatible_small_squares'])
u = t*t+t+1
g = v*(t*w)**2
sig = (sum(317**i for i in range(5))*632*22172*(z+1)*u
       *prod(p*p+p+1 for p, _ in j['compatible_small_squares']))
m = 104*sig
a = 105*g-m
b = m
assert a > 0
assert (a % 17, b % 17) == (4, 11)
disc = (b*b+4*a*(b-157)) % 17
assert disc == 12 and pow(disc, 8, 17) == 16
assert all((-a*r*r+b*r+b-157) % 17 for r in range(17))

# Factor the known part of the modulus, without factoring U.
factors = [2**615, 11, 13, 23, 79, 241, 311, 2961121]
factors += [ell for _, fs in j['compatible_small_squares'] for ell in fs]
assert len(factors) == len(set(factors))
assert prod(factors)*u == m
assert all(gcd(g, x) == gcd(105*157, x) == 1 for x in factors+[u])
roots = [int(sqrt_mod((-157*pow(105*g, -1, x)) % x, x)) for x in factors]
roots.append(pow(105*v*w*y, -1, u))
r, modulus = map(int, crt(factors+[u], roots))
assert modulus == m and gcd(r, m) == 1
assert (105*g*r*r+157) % m == 0
formal_output = (105*g*r*r+157)//m
square_output = r*r+r+1
assert (square_output-formal_output)*m == -a*r*r+b*r+b-157
assert square_output != formal_output
print('prefix and full modulus digits:', len(str(g)), len(str(m)))
print('A mod 17, B mod 17, discriminant mod 17:', a%17, b%17, disc)
print('F mod 17 possibilities:', sorted({(-a*k*k+b*k+b-157)%17 for k in range(17)}))
print('CRT representative digits:', len(str(r)))
print('CRT representative:', r)
print('Formal cofactor output differs from r²+r+1:', square_output != formal_output)
print('Representative is not asserted prime; actual sigma/excess is not inferred for it.')

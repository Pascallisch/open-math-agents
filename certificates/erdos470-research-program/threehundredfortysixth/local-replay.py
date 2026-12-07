"""Exact checks for R346 local restrictions; not a search for odd weird integers."""
from collections import Counter
from math import isqrt, prod

L = 100_000
sieve = bytearray(b'\1') * (L + 1)
sieve[:2] = b'\0\0'
for r in range(2, isqrt(L) + 1):
    if sieve[r]:
        sieve[r*r::r] = b'\0' * (1 + (L-r*r)//r)
primes = [r for r in range(3, L+1, 2) if sieve[r]]

def sign(v, r):
    return {0:0, 1:1, r-1:-1}[pow(v % r, (r-1)//2, r)]

def geometric(x, a, r):
    s = 0
    for _ in range(a+1):
        s = (s*x+1) % r
    return s

counts = Counter()
for r in primes:
    if r % 4 != 1:
        continue
    # For local checks, find via exponentiation from a quadratic nonresidue.
    z = next(a for a in range(2,r) if sign(a,r) == -1)
    i = pow(z,(r-1)//4,r)
    roots4 = (i, -i % r)
    assert i*i % r == r-1
    i2 = pow(2,-1,r)
    for E, a in ((3,4), (7,8)):
        vals = [((1-E*x)*i2) % r for x in roots4]
        assert all(geometric(x,a+8*j,r)==1 for j in range(2) for x in roots4)
        assert (4*prod(vals)-(1+E*E)) % r == 0
        if sign(1+E*E,r) == -1:
            assert sum(sign(v,r)==-1 for v in vals)==1
            counts[(E,4)] += 1
    if r % 8 != 1:
        continue
    x = pow(z,(r-1)//8,r)
    roots8 = set(pow(x,k,r) for k in (1,3,5,7))
    assert len(roots8)==4 and all(pow(y,4,r)==r-1 for y in roots8)
    for E,a in ((3,4),(5,6),(7,8)):
        raw = lambda y: (y*(y+2)*(y-1) if E==3 else
                         y*(y*y-5) if E==5 else 1-7*y)
        vals = [(raw(y)*i2) % r for y in roots8]
        assert all((geometric(y,a+8*j,r)-E*y-raw(y)) % r==0
                   for j in range(2) for y in roots8)
        if E==5:
            assert all((raw(y)*raw(pow(y,-1,r))-26) % r==0 for y in roots8)
            if sign(26,r)==-1:
                assert sum(sign(v,r)==-1 for v in vals)==2
                counts[(E,8)] += 1
        else:
            c = 34 if E==3 else 2402
            assert (16*prod(vals)-c) % r==0
            if sign(c,r)==-1:
                assert sum(sign(v,r)==-1 for v in vals)%2 == 1
                counts[(E,8)] += 1

# Independently enumerate residues modulo the relevant fixed periods.
from math import gcd, lcm
def legendre_from_residue(v, r):
    if v==2: return 1 if r%8 in (1,7) else -1
    if v==3: return 1 if r%12 in (1,11) else -1
    if v==10: return legendre_from_residue(2,r)*(1 if r%5 in (1,4) else -1)
    n={26:13,34:17,2402:1201}[v]
    assert sieve[n] and n%4==1
    return legendre_from_residue(2,r)*sign(r,n)
for E, d, v, f, num in ((3,1,2,8,1),(5,1,3,12,1),(3,4,10,40,1),
                         (7,4,2,8,1),(3,8,34,8*17,1),(5,8,26,8*13,2),
                         (7,8,2402,8*1201,1)):
    modulus=lcm(f,d)
    den=sum(gcd(r,modulus)==1 for r in range(modulus))
    hit=sum(gcd(r,modulus)==1 and r%d==1%d and legendre_from_residue(v,r)==-1
            for r in range(modulus))
    print(E,d,'classes',hit,'/',den,'extra residues per hit',num)
    assert hit*(2 if d==1 else 4 if d==4 else 8)==den
print('auxiliary primes sampled through',L,'with negative character',sorted(counts.items()))

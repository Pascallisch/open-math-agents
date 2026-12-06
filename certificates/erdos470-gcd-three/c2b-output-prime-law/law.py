# Output-prime power-residue law for the 312-power seed at deficiency eight.
# C = B * prod p_i^312, sigma(C) = 2C - 8.  Every prime l | Phi_313(p_i) divides C-4, so
# 4/B must be a 312th power residue mod l.  We tabulate which l = 1 mod 626 are "bad"
# (4/B not a 312th power) and sieve fresh primes p by p mod l of order 313.
from sympy import isprime, primerange, factorint
from math import gcd, log, prod
from fractions import Fraction
B = 9*313*17047**4*2159636974787**2
assert isprime(17047) and isprime(2159636974787) and isprime(313)
sB = 13*314*sum(17047**i for i in range(5))*sum(2159636974787**i for i in range(3))
need = log(2*B/sB)          # required log of prod p/(p-1) over fresh primes (to first order)
print('sigma(B)/B =', float(Fraction(sB,B)), ' required sum log p/(p-1) =', round(need,6))
print('v2(sigma(B)) =', (sB & -sB).bit_length()-1)
L = int(__import__('sys').argv[1]); X = int(__import__('sys').argv[2])
ells = [l for l in range(627, L, 626) if isprime(l)]
bad=[]; stats={'auto_square_fail':0}
for l in ells:
    a = 4*pow(B, -1, l) % l
    if pow(a, (l-1)//2, l) != 1: stats['auto_square_fail'] += 1
    g = gcd(312, l-1)
    if pow(a, (l-1)//g, l) != 1: bad.append(l)
print('primes l = 1 mod 626 below', L, ':', len(ells), ' bad:', len(bad), ' fraction bad %.3f' % (len(bad)/len(ells)),
      ' quadratic failures (must be 0):', stats['auto_square_fail'])
# roots of order 313 for each bad l
roots = {}
for l in bad:
    # find generator of the order-313 subgroup
    for h in range(2, l):
        z = pow(h, (l-1)//313, l)
        if z != 1: break
    roots[l] = {pow(z, k, l) for k in range(1, 313)}
Bprimes = set(factorint(B))
tot = surv = 0.0; n=ns=0; first_bad={}
for p in primerange(71, X):
    if p in Bprimes or p % 313 == 1: continue
    n += 1; tot += log(p/(p-1))
    hit = next((l for l in bad if p % l in roots[l]), None)
    if hit is None:
        ns += 1; surv += log(p/(p-1))
print('fresh primes 71..%d: %d, sum log p/(p-1) = %.4f' % (X, n, tot))
print('not excluded by a bad output prime below %d: %d (%.1f%%), sum log p/(p-1) = %.4f' % (L, ns, 100*ns/n, surv))

"""Exact residue check and primality witnesses by trial division."""
from math import isqrt
def prime(n):
    return n >= 3 and n % 2 and all(n % d for d in range(3,isqrt(n)+1,2))
def chi(n):
    s = pow(n % 23, 11, 23)
    return -1 if s == 22 else s
orders = (3,5,7,127)
assert tuple(map(chi,orders)) == (1,-1,-1,1)
sigs = {r: tuple(chi(sum(pow(r,j,23) for j in range(w))) for w in orders)
        for r in range(1,23)}
rows = [r for r in sigs if sigs[r] == (1,-1,-1,1)]
assert rows == [1]
assert (13335 % 23, 13312 % 23) == (18,18)
assert not any((18*s - 1) % 23 == 0 for s in (0,1))
print('four-sign survivor residues:',rows,'; then pure-23 residual is impossible')
# Positive control: a fully compatible supplier for just one of the four outputs.
p=1847221
q=(p*p+p+1)//3
assert prime(p) and prime(q)
assert p>1840230 and p%3==1 and p%23==22
assert p*p+p+1==3*q and q!=3 and chi(q)==chi(3)==1
print('single exact 3-supplier:',p,q,'both output primes split')

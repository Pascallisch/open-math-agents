#!/usr/bin/env python3
from math import isqrt

def divisors(n):
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(lo+[n//d for d in lo]))

def sigma(n):return sum(divisors(n))

N=351351;H=4563;p=7;q=11;E=sigma(N)-2*N
assert N==H*p*q and E==18 and E<3*min(p,q)
defects={r:2*(N//r)-sigma(N//r) for r in (3,7,11,13)}
assert all(v>0 for v in defects.values())
coins=[d for d in divisors(H) if d<=E]
sums={0}
for d in coins:sums|={s+d for s in sums if s+d<=E}
assert coins==[1,3,9,13]
assert all(E-z not in sums for z in (0,p,q))
assert E-p-q in sums
assert E-p==q and E-q==p
print('N,E,defects:',N,E,defects)
print('H-divisors <= E:',coins,'two-anchor E=7+11; both t=1')

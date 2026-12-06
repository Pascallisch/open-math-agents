"""Finite CRT and exact-order controls for the simultaneous-order sieve."""
from math import gcd, lcm
from sympy import kronecker_symbol, primerange, totient

for conductor in (-8,-24,-40,-56,-72):
    for m in (3,5,7,9,15,21,25,33,45,49):
        f=abs(conductor)
        # -72 induces the character of -8 with 3 additionally exempt; its
        # nontrivial even component still guarantees the same half split.
        modulus=lcm(f,m)
        a=[v for v in range(1,modulus,m) if gcd(v,modulus)==1]
        values=[int(kronecker_symbol(conductor,v)) for v in a]
        assert len(a)>0 and values.count(1)==values.count(-1)==len(a)//2
print('Odd progression orders: exact half split over five even-conductor controls.')

menu=(3,5,9,15,25)
count=0
for ell in primerange(7,1000):
    if kronecker_symbol(-40,ell)!=-1:
        continue
    active=[m for m in menu if (ell-1)%m==0]
    if not active:
        continue
    rows={}
    for x in range(1,ell):
        t=x;k=1
        while t!=1:
            t=t*x%ell
            k+=1
        if k in active:
            rows.setdefault(k,set()).add(x)
    assert set(rows)==set(active)
    assert all(len(rows[m])==totient(m) for m in active)
    assert sum(len(w) for w in rows.values())==len(set().union(*rows.values()))
    count+=1
    if len(active)>=3:
        print('auxiliary prime',ell,'orders',active,'class counts',[len(rows[m]) for m in active])
        break
assert count

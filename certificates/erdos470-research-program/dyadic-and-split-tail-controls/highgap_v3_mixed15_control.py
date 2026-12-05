"""Exact positive local mixed-supplier control; not a target equality."""
from math import prod,gcd,isqrt
from sympy import factorint
from functools import lru_cache
@lru_cache(None)
def proof(n):
    if n<10**9:
        assert n>=2 and all(n%d for d in range(2,isqrt(n)+1))
        return
    fac={int(k):v for k,v in factorint(n-1).items()}
    assert prod(p**e for p,e in fac.items())==n-1
    for p in fac:proof(p)
    # Lucas full-factorization criterion, allowing a distinct witness per factor.
    for p in fac:
        ok=False
        for a in range(2,101):
            if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1:
                ok=True;break
        assert ok,(n,p)

q=343261;E=240030;X=40005
factor3={3:1,7:1,13:2,19:1,127:1,13759:1}
factor5={5:1,2776700984645101869721:1}
factor15={151:1,25120801021:1,104307291691:1,487157442221805597481:1}
phi3=q*q+q+1
phi5=sum(q**j for j in range(5))
phi15=(q**15-1)//((q-1)*phi3*phi5)
for n,fs in ((phi3,factor3),(phi5,factor5),(phi15,factor15)):
    assert n==prod(p**e for p,e in fs.items())
    for p in fs:proof(p)
proof(q)
outputs=set(factor3)|set(factor5)|set(factor15)
assert all(p in (3,5) or p%3==1 for p in outputs)
assert q>E and q%15==1 and pow(q,3,7)==pow(q,3,127)==1 and q%7!=1 and q%127!=1
U=q**14; sigma=(q**15-1)//(q-1)
assert sigma==phi3*phi5*phi15 and gcd(q,79872*sigma)==1
actual=79872*sigma-80010*U
assert actual<0
res=13312*sigma-13335*U-40005
assert all(res%d==0 for d in (3,5,7,127))
assert res%8==4
assert {26670*z*z%16 for z in range(16)}=={0,8,14}
assert 13312*(E+1)**414 <= 13335*E**414
assert 13312*sigma*(E+1)**413 <= 13335*U*E**413
print('conductor 3 target impossible: true excess must be 6 mod16, conductor-3 form has residues 0,8,14')
print('minimum tail bases >=415; after this supplier at least 414 more')
print('q, target excess, genuine excess:',q,E,actual)
print('Phi3:',factor3,'Phi5:',factor5,'Phi15:',factor15)
print('normalized target residual mod 3,5,7,127,13,23,512:',[res%d for d in (3,5,7,127,13,23,512)])
print('factor primality recursively certified via Lucas; one mixed supplier is deficient')

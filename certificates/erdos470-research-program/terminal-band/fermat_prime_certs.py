"""Pocklington certificates for the extra Fermat-core modulus factors."""
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json
import sympy as sp
root=Path(__file__).resolve().parent
keys=(10949,1749233,2699538733,115057,3160167375768073515250530771525793,
      104766363920641215957168544536885389560421667434134807,79236625382393117320177582087)
@lru_cache(None)
def certify(n):
    if n<1<<64:
        assert sp.isprime(n)
        return dict(n=n,method='deterministic64')
    pieces=[];F=1
    for pp,k in sorted(sp.factorint(n-1,limit=100000).items(),key=lambda z:-z[0]):
        p=int(pp)
        if not sp.isprime(p):continue
        sub=certify(p)
        a=next(t for t in range(2,1024) if pow(t,n-1,n)==1 and gcd(pow(t,(n-1)//p,n)-1,n)==1)
        pieces.append(dict(prime=p,multiplicity=int(k),witness=a,proof=sub));F*=p**k
        if F*F>n:break
    assert (n-1)%F==0 and F*F>n
    return dict(n=n,method='Pocklington',parts=pieces)
def verify(rec):
    n=rec['n']
    if rec['method']=='deterministic64':return n<1<<64 and bool(sp.isprime(n))
    F=1;seen=set()
    for part in rec['parts']:
        q=part['prime'];e=part['multiplicity'];a=part['witness']
        assert q not in seen and q==part['proof']['n'] and verify(part['proof']);seen.add(q)
        assert pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1;F*=q**e
    return (n-1)%F==0 and F*F>n
if __name__=='__main__':
    R=[certify(n) for n in keys];assert all(map(verify,R))
    (root/'fermat-prime-certs.json').write_text(json.dumps(R));print(len(R))

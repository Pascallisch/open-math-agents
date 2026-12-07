"""Recheck both omitted-key partitions independently from the transported validators."""
from json import loads
from math import gcd, prod, isqrt
from pathlib import Path

P = Path(__file__).resolve().parent
floor = 3*10**32
for q, suffix, expected in ((5801,2000,1998),(5807,128,128)):
    directory=P/f'q{q}-decoded'
    keys=loads((directory/f'split-{q}-actual-{suffix}.json').read_text())
    assert len(keys)==len(set(keys))==expected
    found=set()
    small_count=0
    primality={2}
    for row in (directory/f'split-{q}-{suffix}-certs.ndjson').read_text().splitlines():
        rec=loads(row)
        r=rec['r']
        assert r in keys and r not in found and rec['status']=='exact'
        assert rec['p']==101 and rec['q']==q and r>q
        assert all(all(x % j for j in range(3,isqrt(x)+1,2)) and x % 2 for x in (101,q,r))
        assert all((x+1)%ell for x in (101,q,r) for ell in (5,7,13))
        found.add(r)
        t=597415*q*r
        s=597312*(q+1)*(r+1)
        D=t-s
        K=t*s+D
        assert D>0 and gcd(t,s)==1 and rec['resultant']==K
        proof=rec['certificates']
        def prime(x):
            if x in primality:return
            entries=proof[str(x)]
            a=entries['base']
            below=entries['factors']
            assert x>2 and x%2 and 1<a<x and len(below)==len({z for z,e in below})
            assert all(2<=z<x and e>=1 for z,e in below)
            assert prod(z**e for z,e in below)==x-1
            assert pow(a,x-1,x)==1
            for z,e in below:
                prime(z)
                assert gcd(pow(a,(x-1)//z,x)-1,x)==1
            primality.add(x)
        factors=rec['factors']
        assert factors and all(e>=1 for p,e in factors)
        assert len(factors)==len({p for p,e in factors}) and prod(p**e for p,e in factors)==K
        ceiling=isqrt(K-1)
        ds=[1]
        for p,e in factors:
            prime(p)
            ds=[d*p**j for d in ds for j in range(e+1) if d*p**j<=ceiling]
        assert len(ds)==len(set(ds))==rec['small_divisors']
        small_count+=len(ds)
        for f in ds:
            u,x=divmod(f+s,D)
            v,y=divmod(K//f+s,D)
            if x==y==0 and v>=u+2 and u>r and u*v%2 and 3*t*u*v>floor:
                raise ArithmeticError((q,r,u,v))
    assert found==set(keys)
    print(q,'keys',len(found),'short factors',small_count,'proved primes including 2',len(primality),'hits',0)

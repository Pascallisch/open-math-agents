"""Local solvability of F(q,R) = 2A q^a R^c - s σ(q^a) σ(R^c) - d ≡ 0 (mod m) with q,R units mod m (q,R are primes not dividing m,
q,R > θ ≫ m).  Exhaustive over (q mod m, R mod m) with numpy int64 (m < 3·10^4 safe).  Returns (#solutions, #q-classes admitting some R)."""
import numpy as np, sys, json
from math import gcd
def counts(Am,sm,dm,a,c,m):
    r=np.arange(m,dtype=np.int64); units=np.array([gcd(int(x),m)==1 for x in r])
    def pw(x,e):
        out=np.ones_like(x)
        for _ in range(e): out=(out*x)%m
        return out
    def sg(x,e):
        out=np.zeros_like(x); t=np.ones_like(x)
        for _ in range(e+1): out=(out+t)%m; t=(t*x)%m
        return out
    qa=pw(r,a); Rc=pw(r,c); sq=sg(r,a); sR=sg(r,c)
    # F(q,R) = (2A qa) Rc - (s sq) sR - d  mod m : outer products
    F=((np.outer((2*Am*qa)%m,Rc)%m) - (np.outer((sm*sq)%m,sR)%m) - dm)%m
    ok=(F==0)&np.outer(units,units)
    return int(ok.sum()), int(ok.any(axis=1).sum()), int(units.sum())
def primes(n):
    s=np.ones(n+1,bool); s[:2]=False
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=False
    return [int(x) for x in np.nonzero(s)[0]]

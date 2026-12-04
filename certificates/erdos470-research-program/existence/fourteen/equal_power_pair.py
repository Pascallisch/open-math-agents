"""Recover two equal prime powers of any degree from a modular prime product."""
from math import gcd,isqrt,prod
from functools import lru_cache
from collections import Counter
import json
import sympy as sp

def geom(t,e):
    return (t**(e+1)-1)//(t-1)

def polynomial(T,y,e):
    # Σ_iΣ_j p^i q^j grouped by |i−j|, where T=pq and y=p+q.
    totals=[1]
    for _ in range(e):
        totals.append(1+T*totals[-1])
    v=totals[e];prev,cur=2,y
    for k in range(1,e+1):
        v+=cur*totals[e-k]
        prev,cur=cur,y*cur-T*prev
    return v

def reconstruct(h,s,E,T,e):
    C,rem=divmod(2*h*T**e+E,s)
    if rem:return None
    lo=isqrt(4*T)
    if lo*lo<4*T:lo+=1
    hi=T+1
    if hi<lo or polynomial(T,lo,e)>C or polynomial(T,hi,e)<C:return None
    while hi>lo:
        y=(lo+hi)//2
        if polynomial(T,y,e)<C:lo=y+1
        else:hi=y
    y=lo
    if polynomial(T,y,e)!=C:return None
    d=isqrt(y*y-4*T)
    if d*d!=y*y-4*T or (y-d)%2:return None
    p,q=(y-d)//2,(y+d)//2
    if p<2 or p>=q:return None
    assert p*q==T and s*geom(p,e)*geom(q,e)==2*h*T**e+E
    return p,q

@lru_cache(maxsize=20000)
def primepowers(v):
    return tuple(sorted((int(p)**int(b) for p,b in sp.factorint(v).items() if p>2),reverse=True))

@lru_cache(maxsize=25000)
def unitroots(a,e,pe):
    return tuple(map(int,sp.nthroot_mod(a,e,pe,all_roots=True)))

def complete_power(h,s,E,last,e,blocks,st):
    d=2*h-s
    assert d>0 and E>0
    # At most two remaining primes: Bernoulli with their limiting q/(q−1).
    lo=1;hi=4*h//d+2
    while hi-lo>1:
        v=(hi+lo)//2
        if s*geom(v,e)**2>2*h*v**(2*e):lo=v
        else:hi=v
    U=lo
    a=1;b=U+1
    while b-a>1:
        p=(a+b)//2
        if 2*h*p**e<=s*geom(p,e):a=p
        else:b=p
    L=max(last+1,b)
    if L>U:return []
    st['intervals']+=1
    st['penultimate_max']=max(st['penultimate_max'],U)
    delta=2*h*L**e-s*geom(L,e)
    bottom=L*(L+1)
    top=U*(2*h*L**e//delta)
    # Deliberately select prime-power divisors, verifying the product divides s.
    # Taking a smaller CRT modulus merely leaves extra values of T to check.
    components=sorted(set(x for v in blocks for x in primepowers(v)),reverse=True)
    M=1;R=[0]
    for pe in components:
        if gcd(pe,2*h*M)!=1:continue
        target=(-E*pow(2*h,-1,pe))%pe
        A=unitroots(target,e,pe)
        if not A:st['power_obstructions']+=1;return []
        inv=pow(M,-1,pe)
        R=[r+M*((a-r)*inv%pe) for r in R for a in A];M*=pe
        if (top-bottom)*len(R)<20*M:break
    assert s%M==0
    found=[]
    for r in R:
        for T in range(bottom+(r-bottom)%M,top+1,M):
            st['product_tests']+=1
            pq=reconstruct(h,s,E,T,e)
            if pq and L<=pq[0]<=U:found.append(pq)
    return found

def control():
    h=225*37*61;s=403*38*62;p=23;q=29
    rows=[]
    for e in (1,2,3,4,6):
        E=s*geom(p,e)*geom(q,e)-2*h*(p*q)**e
        assert E>0 and reconstruct(h,s,E,p*q,e)==(p,q)
        st=Counter()
        pairs=complete_power(h,s,E,22,e,[403,38,62],st)
        assert (p,q) in pairs
        rows.append(dict(e=e,excess=E,recovered=pairs,counts=st))
    return rows

if __name__=='__main__':print(json.dumps(control()))

#!/usr/bin/env python3
"""Exact support/height interval certificate for the v3=3 donor lane."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt,prod
import sys

REQUIRED=frozenset([5,7,11,17,23,31,47,53,71,107,127])
B=10**8
EXPECTED={191,383,431,6143,6911,8191}
Q_MIN=3710851743743
COMPOSITE_FACTORS={29:7247,30:37,31:5,32:179,33:19,34:311,35:5,36:11}
LATER_FACTORS={39:5,40:433,41:29,42:23,43:5,44:131,45:43,46:11,47:5,48:13,
               49:457,50:16043893,51:5,52:2339,53:23,54:786431,55:5,56:11,
               57:71,58:47,59:5,60:3*2**20-1}

@lru_cache(None)
def prime(n):
    return n>=2 and (n==2 or n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))

@lru_cache(None)
def prime_factors(n):
    ans=[]
    for d in range(2,isqrt(n)+1):
        if d*d>n:
            break
        if n%d==0:
            ans.append(d)
            while n%d==0:
                n//=d
    if n>1:
        ans.append(n)
    return ans

@lru_cache(None)
def forbid(p,r):
    assert p!=r and prime(p) and prime(r)
    if p%r==1:
        return r
    o=r-1
    for s in prime_factors(o):
        while o%s==0 and pow(p,o//s,r)==1:
            o//=s
    assert pow(p,o,r)==1
    return o if o%2 else 0

def bad_orders(p,support):
    return frozenset(o for r in support if r!=p if (o:=forbid(p,r)))

def next_e(e,bad):
    while any((e+1)%o==0 for o in bad):
        e+=2
    return e

@lru_cache(None)
def val(p,e=None):
    return F(p,p-1) if e is None else F((p**(e+1)-1)//(p-1),p**e)

def make_unrestricted_menu():
    primes=set()
    S=F(0)
    for c in range(4):
        x=2*3**c
        while x<=B:
            if x-1>3 and prime(x-1):
                primes.add(x-1)
            x*=2
        S+=F(2,x-2)
    return primes,S

def make_finite_menu(q):
    u=(q+1 & -(q+1)).bit_length()-1
    assert 2**u*27==q+1
    return {p for a in range(1,u+1) for c in range(4)
            if 3<(p:=2**a*3**c-1)<q and prime(p)}

def solve(menu,T,S,q=None,required=REQUIRED,boxes=None):
    assert required<=menu
    tail=1/(1-S)
    optional=sorted(menu-required)
    lower_factor={p:val(p,next_e(2,bad_orders(p,required|({q} if q else set()))))
                  for p in menu}
    suffix=[F(1)]*(len(optional)+1)
    for i in range(len(optional)-1,-1,-1):
        suffix[i]=suffix[i+1]*val(optional[i])
    stats=Counter()
    common=set(menu)
    minrank=10**9
    candidates=[]
    fixed_cap=120

    def height(l,h,H,ps,bads,ee,fixed,d):
        stats['height_nodes']+=1
        if h*tail<=T or l>=2:
            return
        if q and l>T+F(2,(q+1)*H):
            return
        unfixed=set(ps)-fixed
        disp={p:val(p)-val(p,ee[p]) for p in unfixed}
        if q and not unfixed:
            E=(q+1)*(l*H)-2*q*H
            if E==2:
                candidates.append((H,q))
            return
        if not unfixed or (not q and max(disp.values())<=S/15) or d>=fixed_cap:
            stats['retained_boxes']+=1
            if boxes is not None:
                boxes.append((l,h,ps,bads,ee,fixed))
            common.intersection_update(ps)
            nonlocal minrank
            minrank=min(minrank,len(ps))
            return
        p=max(unfixed,key=lambda z:(disp[z],-z))
        e=ee[p];a=next_e(e+2,bads[p])
        old=val(p,e)
        height(l,h*old/val(p),H,ps,bads,ee,fixed|{p},d+1)
        height(l*val(p,a)/old,h,H*p**(a-e),ps,bads,ee|{p:a},fixed,d+1)

    def support(i,l,h,active):
        stats['support_nodes']+=1
        if l>=2 or h*suffix[i]*tail<=T:
            return
        if i<len(optional):
            p=optional[i]
            support(i+1,l,h,active)
            support(i+1,l*lower_factor[p],h*val(p),active|{p})
            return
        stats['support_leaves']+=1
        ps=required|active
        bads={p:bad_orders(p,ps|({q} if q else set())) for p in ps}
        ee={p:next_e(2,bads[p]) for p in ps}
        l=prod(val(p,e) for p,e in ee.items())
        H=prod(p**e for p,e in ee.items())
        height(l,h,H,ps,bads,ee,set(),0)
    support(0,prod(lower_factor[p] for p in required),
            prod(val(p) for p in required),frozenset())
    return stats,common,minrank,candidates

def finite():
    qlist=[27*2**u-1 for u in range(7,29) if prime(27*2**u-1)]
    assert qlist==[6911,27647,442367,7247757311]
    assert set(COMPOSITE_FACTORS)==set(range(29,37))
    for u,d in COMPOSITE_FACTORS.items():
        n=27*2**u-1
        assert 1<d<n and n%d==0
    assert 27*2**28-1==7247757311 and prime(7247757311)
    for q in qlist:
        menu=make_finite_menu(q)
        out=solve(menu,F(2*q,q+1),F(0),q)
        print("finite",q,"menu",len(menu),"stats",dict(out[0]),"candidates",out[3],flush=True)
        assert not out[0]['retained_boxes'] and not out[3]

def unbounded():
    menu,S=make_unrestricted_menu()
    Q=Q_MIN
    out=solve(menu,F(2*Q,Q+1),S)
    stats,common,minrank,hits=out
    assert not hits and stats['retained_boxes']>0
    print("unbounded: menu",len(menu),"tail mass",S,"stats",dict(stats),flush=True)
    print("forced",sorted(common),"minimum counted receiver rank",minrank,flush=True)
    assert EXPECTED<=common and minrank>=18
    return frozenset(common)

def narrow_large_endpoints(required):
    for u in (37,38):
        q=27*2**u-1
        assert prime(q)
        menu=make_finite_menu(q)
        out=solve(menu,F(2*q,q+1),F(0),q,required)
        print("reduced endpoints",q,"menu",len(menu),"stats",dict(out[0]),"candidates",out[3],flush=True)
        assert not out[0]["retained_boxes"] and not out[3]
    assert set(LATER_FACTORS)==set(range(39,61))
    for u,d in LATER_FACTORS.items():
        n=27*2**u-1
        assert 1<d<n and n%d==0
    assert 27*2**61-1==62257761248769736703
    print("all remaining u<=60 composite or excluded; q>=62257761248769736703",flush=True)

if __name__=="__main__":
    if sys.argv[1:]!=["--unbounded"]:
        finite()
    if sys.argv[1:]!=["--finite"]:
        narrow_large_endpoints(unbounded())

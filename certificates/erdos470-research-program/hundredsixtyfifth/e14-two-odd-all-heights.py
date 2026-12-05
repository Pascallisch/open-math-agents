#!/usr/bin/env python3
"""Exact cover of the E14 two-fresh specified dyadic supplier/singleton lane."""
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path
import json

P=(5,7,89,97)
LOW=(2,4,2,4)
TARGET=F(3,2)

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def finite_index(p,e):
    q=p**e
    return F(p*q-1,(p-1)*q)

def box(ps,ex,mask,r,repeated):
    lo=hi=F(1) if repeated else F(r+1,r)
    for i,(p,e) in enumerate(zip(ps,ex)):
        v=finite_index(p,e)
        lo*=v
        hi*=F(p,p-1) if mask&(1<<i) else v
    n=(1 if repeated else r)*prod(p**e for p,e in zip(ps,ex))
    assert lo!=TARGET and hi!=TARGET
    return lo,hi,n

def cover(r, repeated, base=None):
    ps=(*P,r) if repeated else P
    floors=(*LOW,3) if repeated else LOW
    if base is not None:
        ps=(*ps,base)
        floors=(*floors,3)
    k=len(ps); ix=0; bounds=[]; counts={};maxima=list(floors)
    trace=[]
    def visit(ex,mask):
        nonlocal ix,maxima
        ix+=1
        if ix>10000:
            raise RuntimeError("Unresolved coverage, do not interpret this run as a proof.")
        maxima=[max(a,b) for a,b in zip(maxima,ex)]
        lo,hi,n=box(ps,ex,mask,r,repeated)
        if base is None:
            if lo>TARGET:
                kind="overshoots-index"
            elif hi<TARGET:
                kind="deficient-box"
                bounds.append(hi)
            else:
                kind="split"
        else:
            if hi<TARGET:
                kind="no-abundance"
            elif n*(2*lo-3)>7:
                kind="excess-too-large"
            elif not mask:
                if n*(2*lo-3)==7:
                    raise ArithmeticError(f"Exact equality: {(r,base,ex,n)}")
                kind="exact-other-excess"
            else:
                kind="split"
        row={"exponents":list(ex),"free":mask,"decision":kind}
        trace.append(row)
        counts[kind]=counts.get(kind,0)+1
        if kind=="split":
            i=min((i for i in range(k) if mask>>i&1),key=lambda i:ps[i]**(ex[i]+1))
            row["axis"]=i
            inc=tuple(e+(j==i)*(4 if base is not None and i==k-1 else 2) for j,e in enumerate(ex))
            visit(ex,mask^(1<<i)); visit(inc,mask)
    visit(floors,(1<<k)-1)
    return (max(bounds) if bounds else None),trace,counts,maxima

sat=prod(F(p,p-1) for p in P)*F(811,810)
r_max=sat/(TARGET-sat)
assert r_max==F(49009541,259195)
least=prod(finite_index(p,e) for p,e in zip(P,LOW))
rs=[r for r in range(17,int(r_max)+2)
    if r-1<r_max and r not in P and prime(r) and r%3==1
    and all((r+1)%p for p in P)
    and least*F(r+1,r)<TARGET]
assert rs==[73,103,127,151,157,163]
runs=[]
for repeated,expected in [(False,(16,8,34)),(True,(16,10,44))]:
    prefix=[]; terminal=[]
    for r in rs:
        hi,trace,counts,maxima=cover(r,repeated)
        q_upper=F(3)/(3-2*hi)
        print("repeated",repeated,"r",r,"prefix nodes",len(trace),"q <",q_upper)
        prefix.append({"r":r,"upper_i":str(hi),"upper_q":str(q_upper),"trace":trace})
        for q in range(811,int(q_upper)+1,840):
            if q>=q_upper or not prime(q):
                continue
            _,trace,counts,maxima=cover(r,repeated,q)
            terminal.append({"r":r,"q":q,"trace":trace})
            print("terminal",r,q,len(trace),counts)
    pcount=sum(len(row["trace"]) for row in prefix)
    tcount=sum(len(row["trace"]) for row in terminal)
    assert (pcount,len(terminal),tcount)==expected
    runs.append({"repeated":repeated,"prefix":prefix,"terminal":terminal})
    print("Complete",len(rs),"r primes,",pcount,"prefix nodes,",len(terminal),"pairs,",tcount,"terminal nodes.")
json_path=Path(__file__).with_name("e14-two-odd-all-heights-cover.json")
if json_path.exists():
    assert json.loads(json_path.read_text())==runs
else:
    json_path.write_text(json.dumps(runs,indent=2)+"\n")

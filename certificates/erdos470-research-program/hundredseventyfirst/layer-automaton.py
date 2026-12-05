"""Exact search for pairs of adjacent missing proper-divisor subsums at any q-height."""
from collections import deque
from functools import cache
from math import isqrt
from sys import argv

def merge(ranges):
    out=[]
    for a,b in sorted(ranges):
        if out and a<=out[-1][1]+1:
            old,end=out[-1]
            out[-1]=(old,max(end,b))
        else:
            out.append((a,b))
    return out

def sums(coins):
    intervals=[(0,0)]
    for d in coins:
        intervals=merge(intervals+[(a+d,b+d) for a,b in intervals])
    return intervals

def solve(H,q,step=1):
    assert 1<=step<q
    ds=sorted({u for d in range(1,isqrt(H)+1) if H%d==0 for u in (d,H//d)})
    assert H%q and all(q%d for d in range(2,isqrt(q)+1))
    Y=sums(ds);P=sums(ds[:-1]);M=sum(ds);S=M-H;C=M//(q-1)
    assert (M+C)//q<=C
    # Common refinement for the two target digit transitions, addition
    # carry, and the top-bound comparison; each interval uses its left end.
    atom={0}
    for ai,bi in Y:
        for i in range(C+1):
            for j in range(C+1):
                for change in (ai+i-q*j,bi+i-q*j+1):
                    if 0<change<q:atom.add(change)
    for i in range(C+1):
        m=(M+i)%q
        atom.add(m)
        if m+1<q:atom.add(m+1)
    digits=sorted({(a-t)%q for a in atom for t in {0,1,step}})
    @cache
    def update(mask,c):
        return sum(1<<j for j in range(C+1) if any(
            mask>>i&1 and any(a<=c+q*j-i<=b for a,b in Y)
            for i in range(C+1)))
    @cache
    def allowed(a,b,t,z,cm):
        tail=S+z-t-(cm>0)
        intervals=merge([(l+i,r+i) for i in range(C+1) if a>>i&1 for l,r in P]
                      +[(l+i-t,r+i-t) for i in range(C+1) if b>>i&1 for l,r in P])
        v=0
        for l,r in intervals:
            if l>v:break
            v=max(v,r+1)
        return v if v<=tail else None
    start=(1,1,step,0,0)
    route={start:(None,None)}
    todo=deque([start]); tested=set()
    while todo:
        state=todo.popleft()
        a,b,t,z,cm=state
        m=(M+z)%q;n=(M+z)//q
        for c in digits:
            e=(c+t)%q;u=(c+t)//q
            cmp=(e>m)-(e<m)
            out=(update(a,c),update(b,e),u,n,cmp or cm)
            if out in tested:continue
            tested.add(out)
            if out not in route:
                todo.append(out);route[out]=(state,c)
            v=allowed(*out)
            if v is not None: # choose the first positive-length path to out
                chain=[c];cur=state
                while cur!=start:
                    cur,entry=route[cur];chain.append(entry)
                k=len(chain);x=sum(t*q**i for i,t in enumerate(reversed(chain)))+v*q**k
                total=S*q**k+M*(q**k-1)//(q-1)
                assert 0<=x<x+step<=total
                # Independent truncated subset-sum replay for short witnesses.
                if x < 5_000_000:
                    thecoins=[d*q**i for i in range(k+1) for d in ds if i<k or d<H]
                    bits=1;mask=(1<<(x+step+1))-1
                    for d in thecoins:
                        if d<=x+step:bits=(bits | bits<<d)&mask
                    assert not (bits>>x)&(1|(1<<step))
                return len(route),len(digits),k,x
    return len(route),len(digits),None,None

if __name__=='__main__':
    H=906465; s=786975
    qs=map(int,argv[1:]) if len(argv)>1 else (
        q for q in range(s-230,s+60) if all(q%d for d in range(2,isqrt(q)+1)))
    for q in qs:
        one=solve(H,q,1)
        two=solve(H,q,2)
        print(q,"distance-one",one,"distance-two",two)
        assert (one[2] is None) == (q<=786971) if 786745<=q<787035 else True

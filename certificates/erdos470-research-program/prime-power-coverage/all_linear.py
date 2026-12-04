"""Prove semiperfection on all linear third-prime intervals by exact H and q·H layers."""
from bisect import bisect_right
from math import isqrt
from pathlib import Path
from runpy import run_path
import sys

here=Path(__file__).resolve().parent
M=run_path(str(here/'duet_tails.py'))
C=run_path(str(here/'duet_cover.py'))
last,geo=M['last'],M['geo']
def primes_to(n):
    bits=bytearray([1])*(n+1);bits[:2]=bytes(2)
    for k in range(2,isqrt(n)+1):
        if bits[k]:
            bits[k*k::k]=bytes((n-k*k)//k+1)
    return [i for i,x in enumerate(bits) if x]

def rows(a):
    first=last(lambda p:2304*p**3>2310*(p-1)**3)
    for p in primes_to(first):
        if p<=11:continue
        H=1155*p**a;S=2304*geo(p,a)
        if S>=2*H:continue
        rmax=last(lambda r:S*r*r>2*H*(r-1)**2)
        for r in primes_to(rmax):
            if r<=p:continue
            for b in range(1,6):
                if a==b==1:continue
                n=H*r**b;s=S*geo(r,b);delta=2*n-s
                if delta<=0:continue
                lo=r+1
                for nh,sh in ((1155*p**(a-1)*r**b,2304*geo(p,a-1)*geo(r,b)),
                              (H*r**(b-1),S*geo(r,b-1))):
                    if sh>=2*nh:break
                    lo=max(lo,sh//(2*nh-sh)+1)
                else:
                    hi=(s-1)//delta
                    if hi>=lo:yield p,r,b,n,s,delta,lo,hi

def new_intervals(weights):
    out=[(0,0)]
    for d in weights:
        items=sorted(out+[(l+d,r+d) for l,r in out])
        out=[]
        for l,r in items:
            if out and l<=out[-1][1]+1:
                if out[-1][1]<r:
                    out[-1]=(out[-1][0],r)
            else:out.append((l,r))
        if len(out)>100000:
            raise ArithmeticError(('dimension',d))
    return out

def primes_in(l,r):
    # This is only used on narrow windows of exceptional integer endpoints.
    return [v for v in range(l|1,r+1,2) if M['prime'](v)]

def run(a):
    groups=checked=exceptional=mixed=0
    for p,r,b,n,s,d,lo,hi in rows(a):
        factors=[(3,1),(5,1),(7,1),(11,1),(p,a),(r,b)]
        blocks=[1]
        for v,e in factors:
            blocks=[z*v**j for z in blocks for j in range(e+1)]
        blocks.sort()
        G=new_intervals(blocks[:-1])
        V=sorted(G+[(l+n,u+n) for l,u in G])
        # n is strictly deficient, so the two proper-sum copies are disjoint.
        assert s<2*n and blocks[-1]==n
        groups+=1
        for x,y in C['holes'](V):
            l=max(lo,-((y-s)//d));u=min(hi,(s-x)//d)
            if l>u:continue
            if u-l>100000:
                raise ArithmeticError(('wide window',a,p,r,b,l,u))
            checked+=u-l+1
            for q in primes_in(l,u):
                exceptional+=1
                E=s-d*q
                ok=any(max(z,-((y1-E)//q))<=min(t,(E-x1)//q) for x1,y1 in V for z,t in G)
                if not ok:raise ArithmeticError(('CANDIDATE',a,p,r,b,q,E))
                mixed+=1
        if groups%20000==0:print('progress',a,groups,flush=True)
    print('complete first exponent',a,'integer groups',groups,'exceptional integers',checked,'exceptional primes',exceptional,'resolved',mixed,flush=True)

if __name__=='__main__':run(int(sys.argv[1]))

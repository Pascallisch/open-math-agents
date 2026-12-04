"""Two square-prime completions by small-product CRT or the unique near-pole prime."""
from pathlib import Path
from runpy import run_path
from math import prod,gcd,isqrt
from collections import Counter
from functools import lru_cache
from sympy import sqrt_mod,factorint
from itertools import product
here=Path(__file__).resolve().parent
Families=run_path(str(here/'construct.py'))['Families']

@lru_cache(None)
def factors(n):return tuple(factorint(n).items())

def pair(A,B,previous,H,known):
    threshold=2*H*(H*H+H+1)
    assert threshold>0 and B>A>0 and gcd(A,B)==1
    counts=Counter();hits=[]
    def target(x,y,kind):
        if x>previous and y>x and x<=H:
            assert A*(x*x+x+1)*(y*y+y+1)==B*x*x*y*y+1
            hits.append((x,y,kind))
    d=B-A
    x=(A+isqrt(A*A+4*A*d))//(2*d)+1
    assert d*x*x>A*(x+1) and d*(x-1)**2<=A*x
    if previous<x<=H:
        a=A*(x*x+x+1);dnew=B*x*x-a
        y=a//dnew+1
        if y>x and x*y>=threshold and a*(y*y+y+1)==B*x*x*y*y+1:
            target(x,y,'large')
    powers=Counter()
    for n in known:
        for p,e in factors(n):powers[int(p)]+=e
    assert prod(p**e for p,e in powers.items())==A
    mods=[];modulus=1
    for m in sorted((p**e for p,e in powers.items()),reverse=True):
        mods.append(m);modulus*=m
        if modulus>=threshold:break
    roots=[]
    for m in mods:
        v=(-pow(B,-1,m))%m
        loc=sqrt_mod(v,m,all_roots=True)
        if not loc:return counts,hits
        unit=modulus//m
        coeff=unit*pow(unit,-1,m)
        roots.append(tuple(int(t)*coeff%modulus for t in loc))
    for row in product(*roots):
        counts['root classes']+=1
        base=sum(row)%modulus
        for v in range(base or modulus,threshold,modulus):
            if (B*v*v+1)%A:continue
            counts['full product residues']+=1
            rhs=(B*v*v+1)//A-(v*v-v+1)
            if rhs<=0:continue
            dr=(v+1)**2+4*rhs
            z=isqrt(dr)
            if z*z!=dr or (z-v-1)%2:continue
            u=(z-v-1)//2
            disc=u*u-4*v
            if disc<=0:continue
            diff=isqrt(disc)
            if diff*diff==disc and (u+diff)%2==0:target((u-diff)//2,(u+diff)//2,'small')
    return counts,hits

def control(x,y):
    f=(x*x+x+1)*(y*y+y+1);v=(x*y)**2
    assert gcd(f,v)==1
    A=pow(f,-1,v); B=(A*f-1)//v
    hi=2*B//(B-A)
    c,h=pair(A,B,20,hi,[A])
    assert (x,y,'small' if x*y<2*hi*(hi*hi+hi+1) else 'large') in h
    print('positive control',x,y,h,flush=True)

if __name__=='__main__':
    control(23,41);control(23,100003)
    f=Families(500000)
    for c in (2,6):
        K=142*((11**(c+1)-1)//10);L=1875*11**(c-1)
        counts,width,max_end,_,rows=f.sieve(c,8,True)
        assert all(r==2 for _,r,_,_ in rows)
        full=Counter()
        for path,r,lo,hi in rows:
            components=[K]+[q*q+q+1 for q in path]
            A=prod(components);B=L*prod(q*q for q in path)
            stats,h=pair(A,B,path[-1],hi,components)
            if h:
                print('CANDIDATE',c,path,h,flush=True)
                (here/'ALERT-product-pair.txt').write_text(str((c,path,h)))
                raise SystemExit(3)
            full.update(stats)
        print('c',c,'eight primes, prefixes',len(rows),'largest penultimate',max_end,
              dict(full),'integer pairs 0',flush=True)

"""Independent finite filter for three exceptional primes, followed by exact box and binary-tail splitting."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import argparse, json

BINARY=[3,7,31,127,8191,131071,524287]
TAIL=F(1<<31,(1<<31)-1)**2
LIMIT=216769

def primes(n):
    s=bytearray([1])*(n+1);s[:2]=bytes(2)
    for d in range(2,isqrt(n)+1):
        if s[d]:s[d*d::d]=bytes((n-d*d)//d+1)
    return [i for i in range(n+1) if s[i]]

def sigma(p,a):
    return (p**(a+1)-1)//(p-1)

def ratio(p,a):
    return F(p,p-1) if a is None else F(sigma(p,a),p**a)

def ranges(p,records,forbidden):
    cuts=sorted({1}|{row[p] for row in records if p in row})
    for lo,hi in zip(cuts,[n-1 for n in cuts[1:]]+[None]):
        if hi is None:
            yield lo,hi,ratio(p,hi)
        else:
            for e in range(lo,hi+1):
                if gcd(sigma(p,e),forbidden)==1:
                    yield e,e,ratio(p,e)

def plan(cert,E,emit=None):
    ps=primes(LIMIT)
    G=TAIL*prod(F(v+1,v) for v in BINARY)
    assert G*F(17,16)**3<2
    records=[dict(v['factors']) for v in cert]
    integers=[int(v['n']) for v in cert]
    stats=Counter()
    for p in (3,5,7,11,13):
        start=G*ratio(p,None)*(F(p,p+1) if p in BINARY else 1)
        assert start*F(1000,999)**2<2
        for r in ps[bisect_right(ps,p):bisect_right(ps,1000)]:
            if start*ratio(r,None)**2<=2:break
            menu=[q for q in BINARY if q not in (p,r)]
            for mask in range(1<<len(menu)):
                chosen=tuple(v for i,v in enumerate(menu) if mask>>i&1)
                h=prod(chosen);S=prod(v+1 for v in chosen)
                upper0=F(S,h)*TAIL
                if upper0*ratio(p,None)*ratio(r,None)**2<=2:continue
                forbid=prod(v for v in (*chosen,p,r) if E%v)
                for (a,A,u),(b,B,v) in product(ranges(p,records,forbid),ranges(r,records,forbid)):
                    n0=h*p**a*r**b
                    if any(n0%c==0 for c in integers):continue
                    upper=upper0*u*v
                    assert upper<2
                    end=min(LIMIT,(2*upper.denominator-1)//(2*upper.denominator-upper.numerator))
                    if end<=r: continue
                    necessary=sigma(p,a) if a==A else 1
                    if B==b:necessary*=sigma(r,b)
                    for t in ps[bisect_right(ps,r):bisect_right(ps,end)]:
                        if t in chosen or (necessary%t==0 and E%t):continue
                        stats['triples with exponent intervals']+=1
                        if emit:emit(h,S,[(p,a,A),(r,b,B),(t,2 if t in BINARY else 1,None)],chosen)
    return dict(stats)

def search(cert,E,depth_limit=650):
    """Resolve each planner cell by monotone sigma/n intervals and exact tests."""
    counters=Counter(); hits=set(); largest_j=0
    def box(h,S,axes,first,deep):
        nonlocal largest_j
        if deep>depth_limit:
            raise RuntimeError(('unresolved recursion',h,axes,first))
        counters['box visits']+=1
        n=h;su=S; top=h;upper=S; exact_sigma=S
        best=1<<(first-1); which=None
        for i,(p,a,A) in enumerate(axes):
            n*=p**a;su*=sigma(p,a)
            if A is None:
                top*=p-1;upper*=p
            else:
                top*=p**A;upper*=sigma(p,A)
            if a==A:
                exact_sigma*=sigma(p,a)
            elif p**(a+1)<best:
                best=p**(a+1);which=i
        if E%gcd(n,exact_sigma):
            counters['gcd cuts']+=1;return
        lower=su-2*n
        if lower>E:
            counters['excess cuts']+=1;return
        if lower==E:
            hits.add(n);return
        inverse=1<<(first-1)
        if upper*inverse<=2*top*(inverse-1):
            counters['index cuts']+=1;return
        if which is not None:
            p,a,A=axes[which]
            for b,B in ((a,a),(a+1,A)):
                new=axes.copy();new[which]=(p,b,B)
                box(h,S,new,first,deep+1)
            return
        # At an exact H, adding a fresh prime increases a nonnegative
        # excess to at least 2H, well above E in these inputs.
        if all(a==A for _,a,A in axes) and lower>=0 and 2*n>E:
            counters['perfect or abundant prefix']+=1;return
        j=first
        while not all(j%d for d in range(2,isqrt(j)+1)):j+=1
        if j>2000:
            raise RuntimeError(('unresolved binary length',j))
        largest_j=max(largest_j,j)
        if j>first: # Every skipped exponent gives a composite Mersenne number.
            box(h,S,axes,j,deep+1);return
        M=(1<<j)-1
        x=4
        for _ in range(j-2):x=(x*x-2)%M
        if x==0 and n%M:
            box(h*M,S*(M+1),axes,j+1,deep+1)
        box(h,S,axes,j+1,deep+1)
    def emit(h,S,axes,chosen):
        box(h,S,axes,31,0)
    sizes=plan(cert,E,emit)
    return dict(excess=E,scope=sizes,counts=dict(counters),greatest_tested_binary_exponent=largest_j,
                exact_hits=sorted(hits))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('certificate',type=Path)
    p.add_argument('excess',type=int)
    args=p.parse_args()
    assert args.excess in {2,6,10,18,22,138,150}
    rows=json.loads(args.certificate.read_text())['certificates']
    print(json.dumps(search(rows,args.excess),indent=2))

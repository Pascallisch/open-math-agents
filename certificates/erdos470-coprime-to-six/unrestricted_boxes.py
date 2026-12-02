"""Dickson-style search for 3-free odd weird numbers with at most K distinct primes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import isqrt, prod

@lru_cache(maxsize=100000)
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
@lru_cache(maxsize=150000)
def block(p,a):
    n=p**a;return n,(n*p-1)//(p-1)

def divisors(ps,es):
    ds=[1]
    for p,a in zip(ps,es):
        old=ds[:];v=1
        for _ in range(a):v*=p;ds.extend(x*v for x in old)
    return sorted(ds)[:-1]

@lru_cache(maxsize=150000)
def semiperfect_core(ps,es):
    n=prod(p**a for p,a in zip(ps,es));s=prod(block(p,a)[1] for p,a in zip(ps,es));E=s-2*n
    if E==0:return 0
    ds=divisors(ps,es);ds=[d for d in ds if d<=E]
    # Save a short exact subset table, then greedily remove big divisors from the target.
    for cutoff in (5000,100000,500000):
        bits=1;total=0;i=0
        while i<len(ds) and total+ds[i]<=cutoff:
            total+=ds[i];bits|=bits<<ds[i];i+=1
        goal=E
        for d in reversed(ds[i:]):
            if goal<=total and bits>>goal&1:break
            if d<=goal:goal-=d
        if goal<=total and bits>>goal&1:return E
    # Certify a central interval of the complete proper list and thereby E.
    ds=divisors(ps,es);bits=1;b=0
    for i,d in enumerate(ds):
        if b+d>120000:break
        bits|=bits<<d;b+=d
        if b<120:continue
        L=max(1,((~bits)&((1<<(b//2+1))-1)).bit_length())
        if L>E or 2*L>b:continue
        c=b
        for d in ds[i+1:]:
            if d>c-2*L+1:break
            c+=d
        else:
            if E<=c-L:return E
    raise ValueError(('verify unresolved potential weird number',n,E,ps,es))

def run(K,probe=False,first=5):
    stats=Counter();counts=Counter();maxp=Counter();large=[];cores=set()
    def verify(ps,es,n,s):
        stats['nondeficient corners']+=1
        es=list(es)
        for i,p in enumerate(ps):
            while es[i]:
                _,old=block(p,es[i]);_,new=block(p,es[i]-1);sn=s//old*new;nn=n//p
                if sn<2*nn:break
                s,n=sn,nn;es[i]-=1
        sp=tuple(p for p,a in zip(ps,es) if a);se=tuple(a for a in es if a)
        if (sp,se) not in cores:
            semiperfect_core(sp,se);cores.add((sp,se));stats['largest primitive core']=max(stats['largest primitive core'],n)
    def bound(ps):
        if not ps:return Fraction(1)
        def dfs(es,free):
            stats['boxes']+=1
            b=[block(p,a) for p,a in zip(ps,es)];n=prod(v for v,t in b);s=prod(t for v,t in b)
            if s>=2*n:
                if not probe:verify(ps,es,n,s)
                return 0
            A=prod(p if free>>i&1 else t for i,(p,(v,t)) in enumerate(zip(ps,b)))
            B=prod(p-1 if free>>i&1 else v for i,(p,(v,t)) in enumerate(zip(ps,b)))
            if A<2*B:return Fraction(A,B)
            i=min((i for i in range(len(ps)) if free>>i&1),key=lambda i:ps[i]**(es[i]+1));ee=list(es);ee[i]+=1
            return max(dfs(es,free^(1<<i)),dfs(tuple(ee),free))
        return dfs((1,)*len(ps),(1<<len(ps))-1)
    def visit(ps):
        r=K-len(ps);counts[len(ps)]+=1
        if ps:maxp[len(ps)]=max(maxp[len(ps)],ps[-1]);
        U=bound(ps)
        if not U or not r:return
        p=ps[-1]+2 if ps else first
        if probe and r==1:
            q=(2*U.denominator-1)//(2*U.denominator-U.numerator)
            large.append((q,ps));return
        while U.numerator*p**r>2*U.denominator*(p-1)**r:
            if prime(p):visit(ps+(p,))
            p+=2
    visit(())
    print('k',K,'counts',sorted(counts.items()),'max primes',sorted(maxp.items()),'stats',stats,'distinct certified cores',len(cores),'overestimated prime cap',sorted(large,reverse=True)[:4],flush=True)
if __name__=='__main__':
    pa=ArgumentParser();pa.add_argument('k',type=int);pa.add_argument('--probe',action='store_true');pa.add_argument('--first',type=int,choices=(3,5),default=5);a=pa.parse_args();run(a.k,a.probe,a.first)

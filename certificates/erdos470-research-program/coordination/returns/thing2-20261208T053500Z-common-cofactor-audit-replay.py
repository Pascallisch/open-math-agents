# Signed: Thing 2. Python 3 standard library exact replay.
from functools import lru_cache
from itertools import combinations,product
from math import isqrt,prod
from array import array
import sys

def factors(n):
    F=[]
    for p in range(2,isqrt(n)+1):
        if p*p>n:break
        e=0
        while n%p==0:n//=p;e+=1
        if e:F.append((p,e))
    return tuple(F+([(n,1)] if n>1 else []))

@lru_cache(None)
def divs(F):
    return tuple(sorted(prod(p**i for (p,e),i in zip(F,v)) for v in product(*(range(e+1) for p,e in F))))

def sigma(F):return prod((p**(e+1)-1)//(p-1) for p,e in F)
def named(n):
    F=factors(n);S=sigma(F)
    return F,S-2*n,tuple(2*(n//p)-sigma(tuple((q,a-(q==p)) for q,a in F if a>(q==p))) for p,_ in F)

def sums(L):
    B=1
    for x in L:B|=B<<x
    return B

def indices(B):
    for j,x in enumerate(B.to_bytes((B.bit_length()+7)//8,'little')):
        while x:
            b=x&(-x);yield 8*j+b.bit_length()-1;x-=b

def verify(F,n,E,nonempty=True):
    P=[p for p,_ in F];D=divs(F)
    T={}
    for p in P:
        vals=[d for d in D if d<n and d%p==0 and d<=E]
        T[p]={E-z for z in indices(sums(vals)&((1<<(E+1))-1))}
    rows=[]
    for k in range(1,len(P)+1):
        for R in combinations(P,k):
            HF=tuple((p,e) for p,e in F if p not in R)
            L=divs(HF);S=sum(L)
            C=sums(L)
            u={t for p in R for t in T[p] if t<=S}
            uu=u|{S-x for x in u}
            hit=bool(any(C>>v&1 for v in uu))
            rows.append((R,prod(p**e for p,e in HF),C.bit_count(),len(uu),S+1,hit))
    return rows

def witness(D,E):
    paths={0:()}
    for d in D:
        for s,t in list(paths.items()):
            if s+d<=E and s+d not in paths:paths[s+d]=t+(d,)
        if E in paths:return paths[E]
    return None

def small():
    for n in [945,1575,3770]:
        f,e,ds=named(n);rows=verify(f,n,e)
        print('control',n,e,ds,witness(divs(f)[:-1],e))
        print(*rows,sep='\n')
    ts=[{942-p*y for y in indices(sums(divs(factors(315//p)))) if 0<=942-p*y} for p in (3,5,7)]
    print('R372 low counts',*[len(x) for x in ts],*[len(x&y) for x,y in combinations(ts,2)],len(ts[0]&ts[1]&ts[2]),len(set.union(*ts)))

def odd_census(limit):
    # Smallest odd semiperfect example for which every nonempty tuple fails.
    S=array('I',[0])*(limit//2+1)
    for d in range(1,limit+1,2):
        for n in range(d,limit+1,2*d): S[n//2]+=d
    cc=[0,0,0]
    many=0;hist={};other=[];deep=[]
    for n in range(3,limit+1,2):
        s=S[n//2]
        if s<=2*n:continue
        cc[0]+=1;f=factors(n)
        assert s==sigma(f)
        if any(S[(n//p)//2]>=2*(n//p) for p,e in f):continue
        cc[1]+=1;e=s-2*n
        rows=verify(f,n,e)
        if any(c+u>k for R,h,c,u,k,hit in rows):
            if rows[-1][2]+rows[-1][3]>rows[-1][4]:many+=1
            else:other.append((n,e))
            z=min(len(R) for R,h,c,u,k,hit in rows if c+u>k)
            hist[z]=hist.get(z,0)+1
            if z>=5:deep.append((n,e,z))
            continue
        cc[2]+=1
        cert=witness(divs(f)[:-1],e)
        if cert is None:print('unresolved non-semi case',n,f,e,flush=True);continue
        print('ODD FAIL',n,f,e,cc,named(n)[2],cert,flush=True);print(*rows,sep='\n')
        return
    print('searched',limit,cc,'all-set fires',many,'minimum tuple sizes',hist,'all-set misses',other,'minimum >=5',deep)

if __name__=='__main__':
    small()
    odd_census(int(sys.argv[1]) if len(sys.argv)>1 else 200000)

def residues(n,R,m,r):
    F,E,_=named(n);D=divs(F)
    L=divs(tuple((p,a) for p,a in F if p not in R));S=sum(L)
    C=set(indices(sums(L)));U=set()
    for p in R:
        M=sums(d for d in D if d<n and d%p==0 and d<=E)&((1<<(E+1))-1)
        U.update(E-z for z in indices(M) if E-z<=S)
    U|={S-z for z in U}
    return sum(z%m==r for z in C),sum(z%m==r for z in U),(S-r)//m+1

def refined_controls():
    assert residues(945,(3,),3,0)==(6,16,17)
    assert residues(1575,(5,),5,0)==(12,14,21)
    assert residues(3770,(29,),25,20)==(10,1,10)
    P=[];n=s=1
    for q in range(7,758,2):
        if any(q%d==0 for d in range(3,isqrt(q)+1,2)):continue
        if any((q+1)%p==0 for p in P):continue
        P.append(q);n*=q;s*=q+1
        if s>2*n:break
    from math import gcd
    assert len(P)==61 and P[-1]==757 and gcd(n,s)==1 and s>2*n and all(s//(p+1)<2*(n//p) for p in P)
    print('ordinary controls and residue refinements checked; 61-base PNT-free barrier checked')

if __name__=='__main__':refined_controls()

"""Exact control with both residue repairs, followed by amplification and a fold."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from dataclasses import dataclass
from math import gcd, isqrt, prod


def primes_to(n):
    mask=bytearray(b'\1')*(n+1)
    mask[:2]=b'\0\0'
    for a in range(2,isqrt(n)+1):
        if mask[a]:
            mask[a*a:n+1:a]=b'\0'*((n-a*a)//a+1)
    return [a for a in range(2,n+1) if mask[a]]


def prefixes(xs):
    p=[0]
    for x in xs:p.append(p[-1]+x)
    return p


@dataclass
class Reservoir:
    ground: set
    A: int
    B: int
    choose: object


def reservoir(ps,x,M,d):
    initial=[p for p in ps if x<=p<=5*x//4]
    lanes=defaultdict(list)
    for u,v in zip(initial[::2],initial[1::2]):
        lanes[(v-u)//M].append((u,v))
    pairs=lanes[d];n=len(pairs)
    mid=[p for p in ps if 3*x//2<=p<=7*x//4]
    r=next((r for r in range(1,d) if gcd(r,d)==gcd(1+M*r,M*d)==1),None) if d>1 else 0
    if d>1:assert r is not None
    bases=[p for p in mid if p%(M*d)==1%(M*d)]; ends=[q for q in mid if q%(M*d)==(1+M*r)%(M*d)]
    used=set(); second=[]
    for _ in range(d-1):
        pool=[]
        for p in bases:
            if p in used:continue
            i=bisect_right(ends,p)
            while i<len(ends) and ends[i] in used:i+=1
            if i<len(ends):pool.append((ends[i]-p,p,ends[i]))
        _,p,q=min(pool)
        used.update((p,q));second.append((p,q))
    Tpre=prefixes((q-p)//M for p,q in second)
    triple_primes=[p for p in ps if 2*x<=p<=9*x//4]
    triples=[];used=set()
    for _ in range(M-1):
        pool=[]
        for a,b in zip(triple_primes[::2],triple_primes[1::2]):
            if a in used or b in used:continue
            i=bisect_left(ps,a+b)-1
            while i>=0 and ps[i] in used:i-=1
            if i>=0 and ps[i]>=3*x:pool.append((a+b-ps[i],a,b,ps[i]))
        _,a,b,c=min(pool)
        used.update((a,b,c));triples.append((a,b,c))
    Gpre=prefixes(a+b-c for a,b,c in triples)
    atoms=[v for pair in pairs+second for v in pair]+[v for triple in triples for v in triple]
    assert len(atoms)==len(set(atoms)) and all(x<=v<=5*x and v%M==1 for v in atoms)
    assert all((q-p)//M%d==r for p,q in second)
    assert all((a+b-c)%M==1 for a,b,c in triples)
    baseline=sum(u for u,_ in pairs+second)+sum(c for _,_,c in triples)
    A=baseline+M*Tpre[-1]+Gpre[-1]; B=baseline+M*n*d
    assert A<=B

    def choose(t):
        assert A<=t<=B
        k=(t-baseline)%M
        y=(t-baseline-Gpre[k])//M
        j=y*pow(r,-1,d)%d if d>1 else 0
        nbig,rem=divmod(y-Tpre[j],d)
        assert rem==0 and 0<=nbig<=n
        S={pair[i<nbig] for i,pair in enumerate(pairs)} | {pair[i<j] for i,pair in enumerate(second)}
        for i,(a,b,c) in enumerate(triples): S.update((a,b) if i<k else (c,))
        assert sum(S)==t
        return S

    answer=Reservoir(set(atoms),A,B,choose)
    for t in range(A,B+1): assert choose(t)<=answer.ground
    print(f'M={M} block={x} d={d} n={n} CRT pairs={d-1} triples={M-1} bare width={B-A}; every point checked')
    return answer


def amplified(S,J,p,q):
    A,B=S.A,S.B
    K=p*sum(S.ground); gap=q-p
    ground={s*v for s in S.ground for v in (p,q)}
    assert len(ground)==2*len(S.ground) and not (J.ground & ground)
    assert J.B-J.A>=gap-1

    def choose(t):
        i=min(B,(t-K-J.A)//gap)
        assert i>=A
        chosen=S.choose(i)
        R={s*(q if s in chosen else p) for s in S.ground}
        R.update(J.choose(t-K-gap*i))
        assert sum(R)==t
        return R

    return Reservoir(ground|J.ground,K+gap*A+J.A,K+gap*B+J.B,choose)


def fold(S,p):
    assert S.B-S.A>=p-1 and all(s%p for s in S.ground)
    X,Y=(1+p)*S.A,(1+p)*S.B
    def choose(t):
        i=min(S.B,(t-S.A)//p)
        R={p*s for s in S.choose(i)}|S.choose(t-p*i)
        assert sum(R)==t
        return R
    return Reservoir(S.ground|{p*s for s in S.ground},X,Y,choose)


M=4;x=100000
p_all=primes_to(40*x)
classes=[p for p in p_all if p%M==1]
S=reservoir(classes,x,M,3)
J=reservoir(classes,6*x,M,6)
p=classes[bisect_left(classes,31*x)];q=classes[bisect_left(classes,p+5000)]
assert q-p<=J.B-J.A+1
K=amplified(S,J,p,q)
r=classes[bisect_right(classes,q)]
T=fold(K,r)
for label,ans in [('amplified',K),('one-prime fold',T)]:
    for k in range(65):
        t=ans.A+(ans.B-ans.A)*k//64
        assert ans.choose(t)<=ans.ground
    print(f'{label}: ground {len(ans.ground)} exact span {ans.B-ans.A}; endpoints and 63 interior targets checked')
# All coins exist before first abundance from core H=3.
prefix=[p for p in classes if x<=p<=r]
# Bound the reciprocal sum from above with integers; log(3/2) > 2/5.
scale=10**8
assert 5*sum((scale+p-1)//p for p in prefix)<2*scale
used_primes={p,q,r}|S.ground|J.ground
assert used_primes<=set(prefix)
assert q-p>=5000
print(f'deficient H=3 prefix of {len(prefix)} exterior primes through {r}; amplifier gap {q-p}')

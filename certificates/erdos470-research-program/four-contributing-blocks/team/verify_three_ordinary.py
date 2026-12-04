"""Static, tail-inclusive Cartesian checks independent of the adaptive ordinary-root programs."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations,product
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import json,sys

here=Path(__file__).parent
@lru_cache(None)
def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

@lru_cache(None)
def mersennes(J):
    assert 2<=J<=60
    composite={11:23,23:47,29:233,37:223,41:13367,43:431,47:2351,53:6361,59:179951}
    small=[]
    for j in range(2,J+1):
        if not prime(j):continue
        q=2**j-1
        if j in composite:
            assert q%composite[j]==0 and 1<composite[j]<q
        else:
            assert prime(q)
            small.append(q)
    return tuple(small)

@lru_cache(None)
def index(q,e):
    return (q,q-1) if e is None else (sum(q**t for t in range(e+1)),q**e)

def cert_index(records):
    groups=defaultdict(list);seen=set()
    for cert in records:
        factors=dict(cert['factors']);n=prod(q**e for q,e in factors.items());sigma=prod(index(q,e)[0] for q,e in factors.items())
        assert len(factors)==len(cert['factors']) and all(prime(q) and e>0 for q,e in factors.items())
        assert n==int(cert['n']) and sigma-2*n==int(cert['excess'])>0
        ds=tuple(map(int,cert['witness']))
        assert all(0<d<n and n%d==0 for d in ds) and len(set(ds))==len(ds)
        assert sum(ds) in (sigma-2*n,n)
        assert n not in seen
        seen.add(n);groups[tuple(sorted(q for q in factors if q&(q+1)))].append(factors)
    return groups

def static_bound(ordinary,J,groups):
    M=mersennes(J)
    bases=(*ordinary,*M)
    allowed=[]
    for k in range(len(ordinary)+1):
        for key in combinations(ordinary,k):
            allowed.extend(f for f in groups.get(key,[]) if all(q in bases and (q in ordinary or e==1) for q,e in f.items()))
    masks=[];rats=[]
    for q in bases:
        if q in ordinary:opts=sorted({f[q]-1 for f in allowed if q in f})+[None]
        else:opts=[0,1]
        masks.append([sum(1<<j for j,f in enumerate(allowed) if e is None or f.get(q,0)<=e) for e in opts])
        rats.append([index(q,e) for e in opts])
    best_s,best_n=0,1
    def visit(i,mask,s,n):
        nonlocal best_s,best_n
        if i==len(bases):
            if not mask and s*best_n>best_s*n:best_s,best_n=s,n
            return
        for bit,(num,den) in zip(masks[i],rats[i]):visit(i+1,mask&bit,s*num,n*den)
    visit(0,(1<<len(allowed))-1,1,1)
    return F(best_s,best_n),prod(map(len,rats))

def check_pair_bounds():
    S=json.loads((here.parents[1]/'fifty-divisors'/'mersenne-all-excess.json').read_text())
    groups=defaultdict(list)
    for cert in S['certificates']:
        f=dict(cert['factors'])
        if any(e>1 and q&(q+1)==0 for q,e in f.items()):continue
        groups[tuple(sorted(q for q in f if q&(q+1)))].append(f)
    result={}
    mu=F(S['mersenne_upper'])
    for p,first_omitted_q in ((5,235),(11,16)):
        assert mu*F(p,p-1)*F(first_omitted_q,first_omitted_q-1)**2<=2
        for q in range(p+2,first_omitted_q,2):
            if not prime(q) or q&(q+1)==0:continue
            bound,_=static_bound((p,q),60,groups)
            bound*=F(2**60,2**60-2)
            assert bound<2
            cut=2/(2-bound)
            high=(cut.numerator-1)//cut.denominator
            if high>q:result[p,q]=high
    primary={(s['p'],s['q']):s['r_cap'] for s in json.loads((here/'three-ordinary-caps.json').read_text())}
    assert primary==result and len(result)==42
    return result

def check(path,source):
    data=json.loads(path.read_text())
    assert not data['missing']
    groups=cert_index(data['certificates'])
    all_rows=0;cells=0
    tail_only='-pair-' in path.name
    wanted={k:v for k,v in source.items() if not tail_only or k[1]==107}
    seen=set()
    for p,q,rcap,results in data['roots']:
        assert rcap==wanted[p,q] and (p,q) not in seen;seen.add((p,q))
        lo=max(q,10000 if tail_only else 0)
        hi=min(rcap,data['upper'])
        assert [r[0] for r in results]==[r for r in range(lo+1,hi+1) if prime(r) and r&(r+1)]
        for r,J,_,reported in results:
            bound,count=static_bound((p,q,r),J,groups)
            assert bound==F(reported) and bound*F(2**J,2**J-2)<2
            cells+=count;all_rows+=1
    assert seen==set(wanted)
    print(path.name,'roots',all_rows,'exact integer certificates',len(data['certificates']),'static cells',cells,flush=True)
    return all_rows,cells

if __name__=='__main__':
    base=check_pair_bounds();print('independent ordinary pair table',len(base),flush=True)
    counts=[check(here/f,base) for f in sys.argv[1:]]
    print('total ordinary triples',sum(c[0] for c in counts),'total exact Cartesian cells',sum(c[1] for c in counts),flush=True)

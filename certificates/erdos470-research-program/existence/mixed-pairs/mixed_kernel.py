"""Construct E=22 witnesses by fixing singleton primes and solving squared-prime CRT tails."""
from bisect import bisect_left,bisect_right
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import json,os,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from product_completion import complete,seed_mod,integer_cap,extend
from jacobi22 import jacobi

CAP=int(os.environ.get('MIXED_KERNEL_CAP','1000000'))
primes=tuple(map(int,sp.primerange(23,CAP+1)))
squared_primes=tuple(p for p in primes if p%3==2)
inert_pool=tuple(map(int,sp.primerange(7,400)))

def prep(a,b,pair):
    h=3**a*5**b*prod(pair)
    s=(3**(a+1)-1)//2*((5**(b+1)-1)//4)*prod(p+1 for p in pair)
    if gcd(h,s)!=1 or s%11==0 or s>=2*h:return None
    kernel=3**(a%2)*5**(b%2)*prod(pair)
    w=isqrt(h//kernel)
    assert kernel*w*w==h
    M,R=seed_mod(s,22,kernel)
    if not R:return None
    two=s&-s
    M,R=extend(M,R,two,kernel*(two//2-11))
    if not R:return None
    return h,s,kernel,w,M,R

def search(a,b,pair,k,seed):
    h0,s0,kernel,w0,M,R=seed;stats=Counter();pending=[];hits=[]
    inert=prod(q for q in inert_pool if q%3==1 and jacobi(-11*kernel,q)<0)
    @lru_cache(maxsize=200000)
    def okay(v):
        return gcd(v,inert)==1 and jacobi(-11*kernel,v)==1
    def visit(h,s,w,left,tail,blocks):
        if s>=2*h:return
        high=integer_cap(h,s,left)
        low=max(23,tail[-1]+1 if tail else 23)
        if left==2:
            for p,q in complete(h,s,w,22,blocks,M,R,low,high,stats,kernel):
                if gcd(p*q,h)==1 and sp.isprime(p) and sp.isprime(q):
                    out=dict(seed_exponents=[a,b],single=pair,squared=tail+[p,q],N=h*(p*q)**2,sigma=s*(p*p+p+1)*(q*q+q+1))
                    Path(__file__).with_name('ALERT-MIXED-KERNEL.json').write_text(json.dumps(out))
                    raise RuntimeError(out)
                hits.append([tail,p,q])
            return
        if high>CAP:pending.append([tail,left,max(low,CAP+1),high])
        for p in squared_primes[bisect_left(squared_primes,low):bisect_right(squared_primes,min(CAP,high))]:
            v=p*p+p+1
            if h%p==0 or s%p==0 or gcd(h,v)>1 or not okay(v):continue
            stats['prefixes']+=1
            visit(h*p*p,s*v,w*p,left-1,tail+[p],blocks+[v])
    visit(h0,s0,w0,k,[],[])
    return dict(pair=pair,kernel=kernel,roots=len(R),seed_mod=M,counts=stats,pending=pending,arithmetic_hits=hits)

def positive_control():
    h=225*37*61;s=403*38*62;K=37*61;w=15;p=23;q=29
    E=s*(p*p+p+1)*(q*q+q+1)-2*h*(p*q)**2
    mod,R=seed_mod(s,E,K);two=s&-s
    mod,R=extend(mod,R,two,K*(two//2-E//2))
    stats=Counter()
    found=complete(h,s,w,E,[],mod,R,p,p,stats,K)
    assert E==5472092434 and found==[(p,q)]
    return dict(prefix=h,kernel=K,excess=E,modulus=mod,roots=len(R),recovered=found,counts=stats)

def main():
    if sys.argv[1:]==['--control']:
        print(json.dumps(positive_control()));return
    a,b,k,ceiling=map(int,sys.argv[1:])
    singles=[p for p in primes if p<=ceiling and p%3==1 and (p+1)%5 and (p+1)%11]
    rows=[];total=0
    for pair in combinations(singles,2):
        total+=1
        seed=prep(a,b,pair)
        if seed:rows.append(search(a,b,pair,k,seed))
    n=sum(len(r['pending']) for r in rows)
    out=Path(__file__).with_name(f'mixed-kernel-{a}-{b}-{k}-{ceiling}.json')
    out.write_text(json.dumps(dict(a=a,b=b,squared_rank=k,single_ceiling=ceiling,all_pairs=total,rows=rows)))
    print(out.name,'pairs',total,'admissible',len(rows),'pending',n,'product tests',sum(r['counts'].get('product_tests',0) for r in rows),flush=True)

if __name__=='__main__':main()

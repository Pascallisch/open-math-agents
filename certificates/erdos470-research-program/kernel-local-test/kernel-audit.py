"""Exact local test on odd squarefree kernels, and the one-fresh-base equation."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd,prod
import argparse,json
from sympy import factorint,isprime

def v2(v):
    return (v & -v).bit_length()-1

@lru_cache(None)
def odd_primes(v):
    return tuple(int(p) for p in factorint(v>>v2(v)))

def factors_upto(limit):
    factors=[[] for _ in range(limit+1)]
    squarefree=bytearray([1])*(limit+1)
    for p in range(3,limit+1,2):
        if factors[p]:
            continue
        for n in range(p,limit+1,2*p):
            factors[n].append(p)
        for n in range(p*p,limit+1,2*p*p):
            squarefree[n]=0
    return factors,squarefree

def parity_donors(u,primes):
    base=sum(v2(p+1) for p in primes)
    required=v2(2*(u+1)) if u%8!=7 else max(4,base)
    if base>required:
        return []
    if base==required:
        return [1]
    assert required==base+1
    return primes

def split_at(v,u):
    return all(pow((-u)%p,(p-1)//2,p)==1 for p in odd_primes(v))

def test(u,ps):
    """Yield (donor,A,M), where (A,M)=(minimal seed, sigma(minimal seed))."""
    donors=parity_donors(u,ps)
    if not donors or not all(split_at(p+1,u) for p in ps):
        return
    sigma=prod(p+1 for p in ps)
    for p in donors:
        if p==1:
            yield 1,u,sigma
        elif split_at(p*p+1,u):
            yield p,u*p*p,sigma*(p*p+1)

def target(A,M):
    """All q coprime to A and positive even e with sigma(A q^e)=2 A q^e+2."""
    d=2*A-M
    if d<=0:
        return None
    q=2*A//d
    if q<3 or q%2==0 or gcd(q,A)>1 or not isprime(q):
        return None
    b=2*A-d*q
    if b==0:
        return None
    g=q+1
    e=2
    while b*g<d+2:
        g=q*q*g+q+1
        e+=2
    if b*g==d+2:
        assert M*((q**(e+1)-1)//(q-1))==2*A*q**e+2
        return q,e
    return None

def census(limit):
    ps,squarefree=factors_upto(limit)
    counts=Counter()
    residues=Counter()
    small={}
    hits=[]
    digest=sha256()
    for u in range(3,limit+1,2):
        if not squarefree[u]:
            continue
        counts['kernels']+=1
        rows=list(test(u,ps[u]))
        if not rows:
            continue
        counts['locally_admissible']+=1
        residues[str(u%8)]+=1
        small.setdefault(str(u%8),u)
        for p,A,M in rows:
            counts['rows']+=1
            digest.update(f'{u} {p}\n'.encode())
            if M==2*A+2:
                hits.append([u,p,1,0])
            hit=target(A,M)
            if hit:
                hits.append([u,p,*hit])
    return dict(limit=limit,counts=dict(counts),by_residue=dict(residues),
                first_by_residue=small,accepted_rows_sha256=digest.hexdigest(),exact_hits=hits)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('limit',type=int,nargs='?',default=250000)
    print(json.dumps(census(parser.parse_args().limit),sort_keys=True,indent=2))

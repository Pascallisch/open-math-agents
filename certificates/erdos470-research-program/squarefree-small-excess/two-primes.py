"""Integer sweep of all ordered terminal pairs, with direct exact primality tests."""
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod
import json

def prime(x):
    return x >= 2 and (x==2 or x%2!=0 and all(x%a for a in range(3,isqrt(x)+1,2)))

bases=[p for p in range(3,98,2) if prime(p)]
def pairs(K,S,E,lower):
    d=2*K-S
    lo=max(lower,S//d)+1
    hi=(2*S)//d+1
    for p in range(lo|1,hi+1,2):
        q,rem=divmod(S*(p+1)-E,d*p-S)
        if rem==0 and q>p and q%2==1 and gcd(K,p*q)==1:
            yield p,q

def family(E):
    counts=Counter()
    hits=[]
    def visit(first,K,S,support):
        if S>=2*K or E%gcd(K,S):
            return
        if len(support)>=2:
            counts['admissible cores with at least two bases']+=1
            for p,q in pairs(K,S,E,support[-1]):
                counts['odd integral pairs']+=1
                if prime(p) and prime(q):
                    assert S*(p+1)*(q+1)-2*K*p*q==E
                    hits.append(dict(N=K*p*q,primes=support+[p,q]))
        for j in range(first,len(bases)):
            v=bases[j]
            visit(j+1,K*v,S*(v+1),support+[v])
    visit(0,1,1,[])
    return dict(counts=counts,hits=sorted(hits,key=lambda x:x['N']))

def audit_original():
    counts=Counter()
    hits=[]
    for n in range(2,8):
        for tail in combinations([p for p in bases if 7<=p<=43],n):
            K=3*prod(tail)
            S=4*prod(t+1 for t in tail)
            if 6%gcd(K,S) or S>=2*K:
                continue
            counts['deficient admissible cores']+=1
            for p,q in pairs(K,S,6,1):
                counts['fresh odd integral pairs']+=1
                if prime(p) and prime(q):
                    hits.append((K,p,q))
    return dict(counts=counts,hits=hits)

if __name__=='__main__':
    print(json.dumps(dict(original=audit_original(), cutoff=97, full={e:family(e) for e in range(2,31,4)}),indent=2))

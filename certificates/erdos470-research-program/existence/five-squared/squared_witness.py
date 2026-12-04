"""Try direct E=22 witness generation at higher rank, with all new primes squared."""
from bisect import bisect_left,bisect_right
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json,os,sys

DIR=Path(__file__).parent
LIMIT=int(os.environ.get('SQUARED_SCAN_LIMIT','3000000'))
def prime_flags(n):
    x=bytearray([1])*(n+1);x[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if x[p]:
            x[p*p::p]=bytes((n-p*p)//p+1)
    return x

def chi(v):
    if gcd(v,33)>1:return 0
    return (-1 if v%4==3 else 1)*(1 if v%3==1 else -1)*(1 if v%11 in (1,3,4,5,9) else -1)

flags=prime_flags(LIMIT)
inert=prod(p for p in range(5,600) if flags[p] and chi(p)<0 and p%3==1)
eligible=[v for v in range(23,LIMIT+1,6) if flags[v] and chi(v*v+v+1)==1 and gcd(v*v+v+1,inert)==1]
stats=Counter()
pending=[]
best=None

def flags_for_terminal(q):
    if q<=LIMIT: return bool(flags[q])
    return None

def search(m,s,left,tail):
    global best
    d=2*m-s
    if d<=0:return
    if left==1:
        stats['finished_prefixes']+=1
        q=2*m//d
        if q<=tail[-1] or q%6!=5:return
        original=s*(q*q+q+1)-2*m*q*q
        if best is None or abs(original-22)<abs(best[0]-22):best=[original,tail,q,flags_for_terminal(q)]
        if original==22:
            rec=dict(a=A,b=B,tail=tail+[q],N=m*q*q,sigma=s*(q*q+q+1),prime_q=flags_for_terminal(q))
            (DIR/'ALERT-SQUARED-WITNESS.json').write_text(json.dumps(rec))
            raise RuntimeError(rec)
        return
    lo=tail[-1]+1
    # Replacing each of the remaining distinct primes by its first p gives the cap.
    hi=(2*m*left-1)//d+1
    low=1
    while hi-low>1:
        p=(hi+low)//2
        if s*(p*p+p+1)**left>2*m*p**(2*left):low=p
        else:hi=p
    hi=low
    stats['largest_nonterminal_bound']=max(stats['largest_nonterminal_bound'],hi)
    if hi>LIMIT:
        pending.append([tail,lo,hi,left])
    for p in eligible[bisect_left(eligible,lo):bisect_right(eligible,min(hi,LIMIT))]:
        if s%p==0 or gcd(m,p*p+p+1)>1:continue
        stats['eligible_prefixes']+=1
        search(m*p*p,s*(p*p+p+1),left-1,tail+[p])

def main():
    global A,B,best
    K=int(sys.argv[1])
    for x in sys.argv[2:]:
        A,B=map(int,x.split(','))
        assert A%4==1 and not B%2
        m=3**A*5**B
        s=(3**(A+1)-1)//2*((5**(B+1)-1)//4)
        stats.clear();pending.clear();best=None
        search(m,s,K,[22])
        rec=dict(k=K,a=A,b=B,eligible_prime_count=len(eligible),counts=dict(stats),unsearched_above_limit=pending,closest_integer_terminal=best)
        out=DIR/f'squared-{K}-{A}-{B}.json'
        out.write_text(json.dumps(rec))
        print(out.name,dict(stats),'extras',len(pending),'best',best,flush=True)

if __name__=='__main__':main()

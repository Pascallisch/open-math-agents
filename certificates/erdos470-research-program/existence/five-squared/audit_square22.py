"""Independently check unrestricted even cofactor powers using multi-axis cells."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import json,sys

stats=Counter()
pending=[]
mod=3*11*13*31  # 13 and 31 are inert for −33.

@lru_cache(maxsize=40000)
def admissible(p,e):
    v=(p**(e+1)-1)//(p-1)
    return gcd(v,mod)==1


def next_e(p,e):
    while True:
        e+=(4 if p==3 else 2)
        if admissible(p,e): return e


def info(row):
    m=s=u=d=1
    for p,e,f in row:
        t=p**e;v=(p*t-1)//(p-1)
        m*=t;s*=v
        if f:u*=p;d*=p-1
        else:u*=v;d*=t
    return m,s,u,d


def segments(row,target):
    """Every retained point has a unique first coordinate below its corner."""
    corner=row[:]
    while True:
        corner=[(p,next_e(p,e) if f else e,f) for p,e,f in corner]
        m,s,_,_=info(corner)
        if s-2*m>target:break
    start=row[:]
    for i,(p,max_e,f) in enumerate(corner):
        if not f:continue
        e=start[i][1]
        while e<max_e:
            child=start[:];child[i]=(p,e,False)
            yield child
            e=next_e(p,e)
        start[i]=(p,max_e,True)


def primes(n):
    z=bytearray([1])*(n+1);z[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if z[p]:z[p*p::p]=bytes((n-p*p)//p+1)
    return z

# Large caps are separately recorded if ever encountered.
CAP=2500000
sieve=primes(CAP)

def check(row,k):
    m,s,u,d=info(row)
    if not k:
        stats['cells']+=1
        if s-2*m==22:
            rec=dict(N=m,sigma=s,factors=[(p,e) for p,e,f in row])
            Path(__file__).with_name('ALERT-AUDIT-SQUARE22.json').write_text(json.dumps(rec))
            raise RuntimeError(rec)
        if s-2*m>22 or u<=2*d or not any(f for _,_,f in row): return
        for child in segments(row,22):check(child,0)
        return
    if s>=2*m:return
    if u>=2*d:
        assert u>2*d
        for child in segments(row,-1):check(child,k)
        return
    low=max(23,row[-1][0]+1)
    # If the last prime is q with exponent at least 2 and E=22<q,
    # q = floor(2m/(2m−s)) for the actual prefix; index is monotone on this cell.
    if k==1:low=max(low,(2*m)//(2*m-s))
    # Exact range from the most generous remaining k equal prime powers.
    hi=(2*d*k-1)//(2*d-u)+1
    lo=1
    while hi-lo>1:
        mid=(lo+hi)//2
        if u*mid**k>2*d*(mid-1)**k:lo=mid
        else:hi=mid
    cap=lo
    stats['max_cap']=max(stats['max_cap'],cap)
    if cap>CAP:
        pending.append([row,k,low,cap]);return
    for p in range(low+(low%2==0),cap+1,2):
        if sieve[p]:
            e=next_e(p,0)
            stats['prime_nodes']+=1
            check(row+[(p,e,True)],k-1)

def main():
    for k in map(int,sys.argv[1:]):
        stats.clear();pending.clear()
        for a,free in [(1,False),(13,True)]:check([(3,a,free),(5,6,True)],k)
        print(json.dumps(dict(k=k,counts=stats,pending=pending)),flush=True)

if __name__=='__main__':main()

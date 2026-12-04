"""Replay conditional rank obstructions by exact integer comparisons using Python 3."""
from bisect import bisect_left
from fractions import Fraction
from functools import cache
from itertools import product, accumulate
from math import gcd, isqrt, prod
from pathlib import Path
import json

B = 9*313*17047**4*2159636974787**2
S = 13*314*((17047**5-1)//17046)*(2159636974787**2+2159636974787+1)
data = json.loads(Path(__file__).with_name('cards.json').read_text())
cut = data['cutoff']
scale = 10**14
max_k = 640

def ceil(x):
    return -(-x.numerator//x.denominator)

@cache
def weight(p):
    partial = sum(Fraction(1,i*p**i) for i in range(1,10))
    return ceil(scale*(partial+Fraction(1,10*p**9*(p-1))))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

@cache
def certify(n):
    if n<1000:
        assert prime(n)
        return
    factors = {int(p):e for p,e in data['primes'][str(n)].items()}
    assert all(p<n and e>0 for p,e in factors.items())
    assert prod(p**e for p,e in factors.items())==n-1
    for p in factors:
        certify(p)
        assert any(pow(a,n-1,n)==1 and gcd(n,pow(a,(n-1)//p,n)-1)==1 for a in range(2,200))

blocked = set()
for p,l in data['orders']:
    assert prime(p) and l%313==1 and p%l!=1 and pow(p,313,l)==1
    certify(l)
    assert B%l and pow(4*pow(B,-1,l),(l-1)//gcd(312,l-1),l)!=1
    blocked.add(p)
# For 103 use the separately certified full Phi_313(103) in planted-prefix.
blocked.update([2,3,5,7,13,17,29,79,103])
pool=[p for p in range(2,cut) if prime(p) and p not in blocked and p%313!=1 and B%p and S%p]
target_x=1-Fraction(S,2*B-8)
log_low=scale*sum(target_x**i/i for i in range(1,36))
needed=log_low.numerator//log_low.denominator
tracked=(19,53,101)
def tag(p):
    return int(p%53==1)+2*int(p%79==1)

classes=[[p for p in pool if p not in tracked and tag(p)==i] for i in range(4)]
prefix=[list(accumulate(map(weight,(row+[cut]*max_k)[:max_k]),initial=0)) for row in classes]

def integer_root(n,k):
    lo,hi=1,2**((n.bit_length()+k-1)//k)
    while lo<hi:
        mid=(lo+hi+1)//2
        if mid**k<=n:
            lo=mid
        else:
            hi=mid-1
    return lo

@cache
def tail(n,i,j,strict):
    if n<0 or min(i,j)<0 or max(i,j)>n:
        return -10**30
    if strict:
        return max(prefix[0][n-i-j+k]+prefix[1][i-k]+prefix[2][j-k]+prefix[3][k]
                   for k in range(max(0,i+j-n),min(i,j)+1))
    # Lower quotas are only zero or one. Select a representative for each
    # required class, allowing a common representative, then fill greedily.
    masks = [(0,0,0,0)] if i==j==0 else (
        [(0,0,0,1),(0,1,1,0)] if i and j else
        [(0,0,0,1),(0,i,j,0)])
    best = -10**30
    for mask in masks:
        m=sum(mask)
        if m<=n:
            chosen=sum(prefix[t][v] for t,v in enumerate(mask))
            rest=sorted((p for t,row in enumerate(classes) for p in row[mask[t]:]))+[cut]*max_k
            best=max(best,chosen+sum(weight(p) for p in rest[:n-m]))
    return best

def rank_floor(bits,strict):
    present={p for p,b in zip(tracked,bits) if b}
    fixed=sum(weight(p) for p in present)
    smallest=19 if 19 in present else 23
    nxt=next(p for p in pool if p>smallest and (p not in tracked or p in present))
    z=Fraction(1,smallest**313)+Fraction(1,nxt**313)+Fraction(1,312*nxt**312)
    radical=2/(S*z)
    radical=radical.numerator//radical.denominator
    def marked_upper(k, how_many):
        if k<len(present):return -10**30
        # In strict mode the two largest bases are distinct. One or both
        # can be fixed primes if they meet the corresponding thresholds.
        thresholds=[integer_root(radical,k)]
        if strict and k>1:
            thresholds.append(integer_root(radical//2,2*(k-1)))
        options=[]
        for threshold in thresholds[:how_many]:
            row=[]
            for t,group in enumerate(classes):
                pos=bisect_left(group,threshold)
                possible=group[pos] if pos<len(group) else max(cut,threshold)
                row.append((t,None,weight(possible)))
            row.extend((None,p,0) for p in present if p>=threshold)
            options.append(row)
        best=-10**30
        for marks in product(*options):
            fixed_marks=[p for t,p,_ in marks if p is not None]
            if len(fixed_marks)!=len(set(fixed_marks)):
                continue
            tags=[t for t,p,_ in marks if t is not None]
            n=k-len(present)-len(tags)
            if n<0:continue
            c1=sum(bool(t&1) for t in tags)
            c2=sum(bool(t&2) for t in tags)
            add=sum(value for t,p,value in marks)
            if strict:
                choices=product(range(((0 if 53 in present else 45)-c1)%52,n+1,52),range((5-c2)%39,n+1,39))
            else:
                choices=[(max(0,int(53 not in present)-c1),max(0,1-c2))]
            for i,j in choices:
                best=max(best,fixed+add+tail(n,i,j,strict))
        return best
    def upper(k):
        return min(marked_upper(k,i) for i in range(3 if strict else 2))
    # Exact count tests admit padding with an untracked zero-class placeholder.
    # A larger k weakens the marked-prime threshold. Bisection uses this nesting.
    lo,hi=max(len(present),1)-1,max_k
    assert upper(hi)>=needed
    while hi-lo>1:
        m=(hi+lo)//2
        if upper(m)<needed:lo=m
        else:hi=m
    assert upper(lo)<needed<=upper(hi)
    return {'minimum':hi,'excluded_upper':upper(lo),'next_upper':upper(hi)}

if __name__=='__main__':
    results=[]
    for bits in product((0,1),repeat=3):
        for strict in (False,True):
            results.append({'present':list(p for p,b in zip(tracked,bits) if b),'strict':strict,**rank_floor(bits,strict)})
    print(json.dumps({'witnesses':len(data['orders']),'cutoff':cut,'target_lower_units':needed,'results':results},indent=2))

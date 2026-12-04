"""Search squared tails in a fixed grid of small seed powers and infinite remainders."""
from math import gcd,isqrt,prod
from collections import Counter
from bisect import bisect_left,bisect_right
from pathlib import Path
from functools import lru_cache
import json,sys

def jacobi(a,n):
    a%=n;sign=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):sign=-sign
        if a%4==n%4==3:sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0

table=bytearray([1])*3000001
table[:2]=bytes(2)
for d in range(2,isqrt(len(table))+1):
    if table[d]:table[d*d::d]=bytes((len(table)-1-d*d)//d+1)
bad=prod(p for p in range(3,251) if table[p] and (jacobi(-33,p)<0 or p in (3,11)))
@lru_cache(maxsize=100000)
def eligible(p):
    v=p*p+p+1
    return bool(table[p] and p%3==2 and gcd(v,bad)==1 and jacobi(-33,v)==1)


prime_cache=[p for p in range(23,len(table),6) if eligible(p)]

def allowed_range(lo,hi):
    yield from prime_cache[bisect_left(prime_cache,lo):bisect_right(prime_cache,hi)]
    if hi>=len(table):
        from sympy import primerange
        for p in primerange(max(lo,len(table)),hi+1):
            v=p*p+p+1
            if p%3==2 and gcd(v,bad)==1 and jacobi(-33,v)==1:yield p

def solve(K):
    stats=Counter()
    def visit(m,s,u,d,k,last,tail,axes):
        if s>=2*m:return
        assert u<2*d, ('split seed grid',tail,axes)
        if k==1:
            lo=max(last+1,2*m//(2*m-s))
            hi=2*d//(2*d-u)
        else:
            # An upper bound from infinite powers and Bernoulli.
            lo=last+1
            hi=(2*d*k-1)//(2*d-u)+1
            down=1
            while hi-down>1:
                v=(hi+down)//2
                if u*(v*v+v+1)**k>2*d*v**(2*k):down=v
                else:hi=v
            hi=down
        stats['max_terminal' if k==1 else 'max_inner']=max(stats['max_terminal' if k==1 else 'max_inner'],hi)
        if k==1:stats['max_terminal_width']=max(stats['max_terminal_width'],hi-lo+1)
        numbers=range(lo+(lo%2==0),hi+1,2) if k==1 else allowed_range(lo,hi)
        for p in numbers:
            v=p*p+p+1
            if k==1:
                stats['potential_terminal_integers']+=1
                # A potential interval of exponents at this fixed last prime is an alert,
                # independently of primality, unless exact lower excess exceeds 22.
                if u*v>2*d*p*p and s*v-2*m*p*p<=22:
                    if all(not free for _,_,free in axes) and s*v-2*m*p*p!=22:continue
                    if p<len(table) and not eligible(p):continue
                    raise RuntimeError(('inspect final cell',axes,tail,p,m,s,u,d))
            else:
                if gcd(prod(tail) if tail else 1,v)>1:continue
                stats['prime_prefixes']+=1
                visit(m*p*p,s*v,u*v,d*p*p,k-1,p,tail+(p,),axes)
    for a,A_free in ((1,False),(13,False),(81,True)):
        for b,B_free in ((6,False),(12,False),(18,False),(40,True)):
            axes=[(3,a,A_free),(5,b,B_free)]
            prod_min=3**a*5**b
            sigma_min=(3**(a+1)-1)//2*((5**(b+1)-1)//4)
            num=den=1
            for p,e,f in axes:
                if f:x,y=p,p-1
                else:y=p**e;x=(p*y-1)//(p-1)
                num*=x;den*=y
            visit(prod_min,sigma_min,num,den,K,22,(),axes)
    return stats

if __name__=='__main__':
    K=int(sys.argv[1]);stats=solve(K)
    print(json.dumps(dict(k=K,counts=stats)))

"""Search E=6 for all a>=2 in n=3^a m, odd squarefree cofactor of prescribed size, 5 absent."""
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt
from sys import argv
from pathlib import Path
import sys
directory = Path(__file__).resolve().parent
library = directory.parents[1] / 'erdos470-coprime-to-six'
sys.path.insert(0, str(library))
from check_factor_bound import integer_pairs

CEILING = 2_000_000
flags=bytearray([1])*(CEILING+1)
flags[:2]=bytes(2)
for p in range(2,isqrt(CEILING)+1):
    if flags[p]:flags[p*p::p]=bytes((CEILING-p*p)//p+1)
PRIMES=[x for x,v in enumerate(flags) if v]

def cprimes(m,s,lower,scaled_s,scaled_m,r):
    for i in range(bisect_left(PRIMES,lower),len(PRIMES)):
        p=PRIMES[i]
        if scaled_s*(p+1)**r<=scaled_m*p**r: return
        if (s*(p+1))%9 and gcd(m,p+1)==1 and gcd(s,p)==1:
            yield p
    raise ArithmeticError(('sieve limit',lower,m,s,r))

def check_last(X,m,s,last,counts):
    den=4*X*m-(3*X-1)*s
    if den<=0:return
    p,rem=divmod((3*X-1)*s-12,den)
    if rem or p<=last:return
    counts['integral last']+=1
    # All terminal integer solutions with the required prime ordering are counted.
    if gcd(m,p)!=1 or (s*(p+1))%9 not in (3,6) or gcd(m*p,s*(p+1))!=1:return
    assert any(p % i==0 for i in range(2,isqrt(p)+1)), ('investigate prime solution',X,m,s,p)

def fixed(X,m,s,last,r,counts):
    counts['fixed',r]+=1
    if r==1:
        check_last(X,m,s,last,counts);return
    left=(3*X-1)*s;right=4*X*m
    assert right>left
    if 12 % gcd(left,right):
        return
    if r==2:
        sig=left//2
        deficit=(right-left)//2
        lo=max(last+1,sig//deficit+1)
        hi=(sig+isqrt(sig*(sig+deficit)-6*deficit))//deficit
        if hi>=lo:
            for p,q in integer_pairs(sig,deficit,lo,hi,6):
                counts['integral pairs']+=1
                if gcd(X*m*p*q,sig*(p+1)*(q+1))==3 and p>last:
                    assert any(p%i==0 for i in range(2,isqrt(p)+1)) or any(q%i==0 for i in range(2,isqrt(q)+1)), ('check prime pair',X,m,p,q)
        return
    lo=max(last+1,left//(right-left)+1)
    for p in cprimes(m,s,lo,left,right,r):
        fixed(X,m*p,s*(p+1),p,r-1,counts)

def unknown(m,s,last,r,counts):
    counts['free',r]+=1
    d=4*m-3*s
    assert d!=0
    if d<0:
        # A proper divisor 3^a m must be deficient.
        X=9
        while X*(-d)<s:
            if gcd(m,(3*X-1)//2)==1:
                fixed(X,m,s,last,r,counts)
            X*=3
        return
    if r==1:
        # E=6 gives X(3s-d*p)=s*p+s+12 with positive left coefficient.
        # Use the integral lower bound 3s-d*p>=1 to bound the exponent.
        maxp=(3*s-1)//d
        if maxp<=last:return
        maxX=s*(maxp+1)+12
        X=9
        while X<=maxX:
            if gcd(m,(3*X-1)//2)==1:
                check_last(X,m,s,last,counts)
            X*=3
        return
    for p in cprimes(m,s,last+1,3*s,4*m,r):
        unknown(m*p,s*(p+1),p,r-1,counts)

def run(k):
    counts=Counter()
    unknown(1,1,5,k,counts)
    print('omega(m)',k,'nodes free',*[counts['free',i] for i in range(k,0,-1)],'nodes fixed',*[counts['fixed',i] for i in range(k,0,-1)],'integral last primes tested',counts['integral last'],'integral terminal pairs',counts['integral pairs'],flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for k in range(int(argv[1]),int(argv[-1])+1):run(k)

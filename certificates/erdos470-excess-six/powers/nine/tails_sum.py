"""Independent final-pair sum search, with a coarse exponent bound at every fifth prime."""
from array import array
from bisect import bisect_left,bisect_right
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four-prime-replay'))
from four_verify import tail
LIMIT=200000

def table():
    flags=[True]*(LIMIT+1)
    for i in range(2,isqrt(LIMIT)+1):
        if flags[i]:
            for j in range(i*i,LIMIT+1,i):flags[j]=False
    return array('I',[p for p in range(7,LIMIT+1,6) if flags[p]])
PRIMES=table()

def ordered(mod,prodcoef,minprime,k):
    if mod>=prodcoef:return
    low=max(minprime+1,mod//(prodcoef-mod)+1)
    # Binary search the greatest integer with (1+1/p)^k > prodcoef/mod.
    upper=max(low+1,2)
    while mod*(upper+1)**k>prodcoef*upper**k:upper*=2
    l=low-1
    while l+1<upper:
        mid=(l+upper)//2
        if mod*(mid+1)**k>prodcoef*mid**k:l=mid
        else:upper=mid
    if l<low:return
    assert l<=LIMIT,('prime table insufficient',l)
    for i in range(bisect_left(PRIMES,low),bisect_right(PRIMES,l)):
        q=PRIMES[i]
        if gcd(prodcoef*q,mod*(q+1))==1:yield q

def run(P,amin,amax):
    ps=(7,19,23,31,P)
    m=prod(ps);s=prod(p+1 for p in ps)
    assert 3*s<4*m
    u=m
    for r in range(4,0,-1):u=4*r*u*u
    upper=2**9*u+12
    amax=min(amax,next(e-1 for e in range(2,1000) if 3**e>upper))
    totals=Counter()
    for e in range(amin,amax+1):
        x=3**e; core=x*m; sigma=(3*x-1)//2*s
        if gcd(2*core,sigma)!=6:continue
        b=sigma//6;a=core//3
        for p in ordered(b,a,P,4):
            totals['p']+=1
            for q in ordered(b*(p+1),a*p,p,3):
                totals['pq']+=1
                for r,t in tail(a*p*q,b*(p+1)*(q+1),q,totals,cap=8000):
                    raise ArithmeticError(('integer solution',e,P,p,q,r,t))
    print('fifth',P,'exponents',amin,amax,'counts',dict(totals),'ordered completions',0,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    core=(7,19,23,31);m=prod(core);s=prod(v+1 for v in core)
    fifths=[]
    for p in PRIMES:
        if p<=core[-1]:continue
        if 3*s*(p+1)**5<=4*m*p**5:break
        if gcd(m*p,s*(p+1))==1:fifths.append(p)
    else:raise ArithmeticError('Prime table ended before the fifth-prime bound')
    print('independent fifth cofactor primes',fifths,flush=True)
    for P in fifths:run(P,int(sys.argv[1]),int(sys.argv[2]))

"""Bound all exponents first, then search supports separately for each exponent."""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bounded_sum import nextpr,terminal

EXEMPT={(13,19,31),(13,19,43)}

def choices(last,h,s,left,a,b,low):
    for p in nextpr(max(last+1,low)):
        if a*(p+1)**left<=b*p**left:return
        if s*(p+1)%25 and gcd(h,p+1)==1:yield p

def power_bound(ps,h,s,left,partial):
    if partial and ps in EXEMPT:return 0
    d=6*h-5*s;assert d
    if d<0:return (s-1)//(-d)
    if left==2:
        lo=ps[-1]+1 if ps else 13
        hi=(5*s+isqrt(25*s*s+5*s*d))//d
        if hi<lo:return 0
        maxs=s*(hi+1)
        return maxs*(5*maxs+1)+10
    best=0
    for p in choices(ps[-1] if ps else 7,h,s,left,5*s,6*h,13):
        best=max(best,power_bound(ps+(p,),h*p,s*(p+1),left-1,partial))
    return best

def check(ps,h,s,left,x,partial,c):
    if partial and ps in EXEMPT:return
    a=(5*x-1)*s;b=6*x*h;d=b-a
    if d<=0 or 10%gcd(a,b):return
    low=max(ps[-1]+1 if ps else 13,a//d+1)
    if left==2:
        if a*(low+1)**2<=b*low**2:return
        den=d*low-a
        cap=low*(a*(low+1)-10)//den
        c['terminal intervals']+=1
        for p,q in terminal(a,d,low,cap,c):
            n=3*x*h*p*q
            assert (5*x-1)*s*(p+1)*(q+1)==2*n+10
            c['answers']+=1;print('WITNESS',n,x,ps,p,q,flush=True)
        return
    for p in choices(ps[-1] if ps else 7,h,s,left,a,b,low):
        check(ps+(p,),h*p,s*(p+1),left-1,x,partial,c)

def run(k):
    assert k in {2,4,6,8,10}
    partial=(k==10);bound=power_bound((),1,1,k,partial)
    print('POWER BOUND',k,bound,flush=True)
    x=25;c=Counter()
    while x<=bound:
        check((),1,1,k,x,partial,c)
        x*=25
    assert c['answers']==0
    print('COMPLETE',k,'outside two exceptional prefixes' if partial else 'entire support',dict(c),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for k in map(int,sys.argv[1:]):run(k)

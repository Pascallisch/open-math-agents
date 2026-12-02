"""For fixed t, bound abundancy over primes passing independent power congruences."""
from argparse import ArgumentParser
from bisect import bisect_right
from functools import lru_cache
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cofactor import P

def combine(x,y):
    if x is None or y is None:return None
    a,n=x;b,m=y
    g=gcd(n,m)
    if (b-a)%g:return None
    k=((b-a)//g*pow(n//g,-1,m//g))%(m//g)
    return ((a+n*k)%lcm(n,m),lcm(n,m))

@lru_cache(None)
def logarithms(m):
    r=1%m;h={}
    while r not in h:
        h[r]=len(h);r=r*25%m
    assert r==1%m
    return h

def power(target,m):
    h=logarithms(m);j=h.get(target%m)
    return None if j is None else (j,len(h))

def global_phase(k,t):
    # Use exact 3-adic congruence and a fixed low portion of the 2-adic
    # condition. Both are necessary across all exponents.
    half=2**(k-1)
    coef=(6-5*half)*t;rhs=30-half*(22+t)
    m=27
    if gcd(coef,m)!=1:return None
    tri=power(rhs*pow(coef,-1,m),m)
    m=2**min(13,k-1)
    return combine(tri,power(5*pow(t,-1,m),m))

@lru_cache(maxsize=500000)
def prime_phase(t,p):
    if t%p==0 or (t+25)%p==0:return None
    d=(p+1)//2
    if d%25==0:return None
    if d%5==0:d//=5
    if gcd(t,d)>1:return None
    one=power((t+25)*pow(5*t,-1,p),p)
    two=power(5*pow(t,-1,d),d)
    return combine(one,two)

def upper(k,t,cut,depth=1):
    initial=global_phase(k,t)
    if initial is None:return False
    data=[(p,v) for p in P[:bisect_right(P,cut)] if (v:=prime_phase(t,p)) is not None and combine(v,initial) is not None]
    # Every fresh prime satisfies the phase of each selected divisor, as the
    # same power of 25 occurs throughout a putative integer.
    def test(prefix,phase,start,depth,s,h):
        rem=k-len(prefix);rows=[]
        for p,v in data[start:]:
            if gcd(h,p+1)>1 or s*(p+1)%25==0:continue
            new=combine(phase,v)
            if new is not None:rows.append((p,new))
        vals=[z[0] for z in rows[:rem]]
        vals.extend([cut+1]*(rem-len(vals)))
        if 5*s*prod(p+1 for p in vals)<=6*h*prod(vals):return False
        if depth==0:return True
        for p,ph in rows:
            if 5*s*(p+1)**rem<=6*h*p**rem:return False
            idx=next(i for i in range(start,len(data)) if data[i][0]==p)
            if test(prefix+(p,),ph,idx+1,depth-1,s*(p+1),h*p):return True
        # All other first primes exceed the cutoff.
        return 5*s*(cut+2)**rem>6*h*(cut+1)**rem
    return test((),initial,0,depth,1,1)

def main():
    ap=ArgumentParser();ap.add_argument('limit',type=int);ap.add_argument('maxk',type=int);ap.add_argument('--cut',type=int,default=1000);ap.add_argument('--depth',type=int,default=1);args=ap.parse_args()
    for t in range(13,args.limit+1,24):
        if t%5==0:continue
        hits=[]
        for k in range(10,args.maxk+1,2):
            if upper(k,t,args.cut,args.depth):hits.append(k)
        print('PARAMETER',t,'possible k',hits,flush=True)
if __name__=='__main__':main()

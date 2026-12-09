"""Planted: toy deficient A, primes q<R (1e6..1e8 / up to 1e10), pairs (2,3),(3,2); d planted; k=2Au-Dv must be in [1,DM): set
kmax=k+margin (random), u-window around u. uv_scan must find (q,R). Must-fail: (i) window [k+1,k+w] (k excluded) -> not found;
(ii) wrong constant d+2 -> not found."""
import random, sympy, time
from math import gcd
from sympy import divisor_sigma
from uvsieve import uv_scan
random.seed(7); mods=[3,4,5,7,11,13]
import json; PAIRS=sorted({tuple(p) for b,p in json.load(open("mid_summary.json"))["closed"]+json.load(open("mid2_closed.json"))})
print("pairs",PAIRS)
ok=bad=mf1=mf2=n=0; t=time.time()
while n<40:
    A=random.randrange(1,3000,2); s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    a,c=random.choice(PAIRS)
    q=int(sympy.nextprime(random.randrange(10**6,10**8))); R=int(sympy.nextprime(random.randrange(q,100*q)))
    if gcd(A*2*3*5*7*11*13,q*R)!=1: continue
    d=2*A*q**a*R**c - s*sum(q**i for i in range(a+1))*sum(R**i for i in range(c+1))
    u=q+R-1; k=2*A*u-D*q*R
    M=3*4*5*7*11*13
    n+=1
    w=random.randrange(1,D*M); kmin=k-random.randrange(w); kmax=kmin+w-1; U0=u-random.randrange(1<<16); U1=U0+(1<<17)
    h=uv_scan(A,s,D,a,c,d,U0,U1,kmax,mods,kmin=kmin)
    if (q,R) in h: ok+=1
    else: bad+=1; print('MISS',A,a,c,q,R,k,kmax)
    if (q,R) in uv_scan(A,s,D,a,c,d,U0,U1,k+w,mods,kmin=k+1): mf1+=1
    if (q,R) in uv_scan(A,s,D,a,c,d+2,U0,U1,kmax,mods,kmin=kmin): mf2+=1
print('UV planted (mid exponent pairs) found',ok,'missed',bad,'| must-fail leaks: k-window',mf1,'wrong-d',mf2,'| %.1fs'%(time.time()-t))

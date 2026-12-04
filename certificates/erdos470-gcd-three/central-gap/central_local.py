# Central-gap local test for deficient two-hole cores h (G(h), s>=30) with d=2h-sigma(h) not dividing 2h.
# N=hQ, gcd(Q,h)=1, every prime of Q > E, E=sigma(N)-2N in the central gap (s,h)=(h-d,h).
# Necessary conditions on E (no information about Q used beyond: odd, coprime, primes > E):
#  (a) gcd(h,sigma(h)) | E                      [gcd(h,sigma h) divides gcd(N,sigma N)=gcd(N,E)]
#  (b) gcd(E,sigma(h)) | 2h                     [it divides sigma(N)-E=2N and is coprime to Q]
#  (c) if 4 | sigma(h): E = 2 mod 4             [sigma(N)=0 mod 4, 2N=2 mod 4]
#      if h is not a square: E even             [sigma(N) even]
# Also k0: least number of exterior primes (> s) for which the saturated index can exceed 2h/sigma(h).
import sys, math
from math import gcd
from sympy import divisors, divisor_sigma as S, nextprime, factorint
def G(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    return s>=4 and (((1<<(s+1))-1)&~B)==((1<<2)|(1<<(s-2)))
MM=int(sys.argv[1])
rows=[]
for m in range(1,MM+1,2):
    h=105*m; sg=int(S(h))
    if sg>=2*h or not G(h): continue
    s=sg-h; d=2*h-sg
    sq=int(math.isqrt(h))**2==h
    adm=[]
    for E in range(s+1,h):
        if E%gcd(h,sg): continue
        if (2*h)%gcd(E,sg): continue
        if sg%4==0 and E%4!=2: continue
        if not sq and E%2: continue
        adm.append(E)
    # k0 via consecutive primes above s
    target=2*h/sg; prod=1.0; k=0; p=s
    while prod<=target:
        p=nextprime(p); prod*=p/(p-1); k+=1
    rows.append((h,factorint(h),s,d,(2*h)%d==0,len(adm),adm[:6],k))
for r in rows: print(r)
nd=[r for r in rows if not r[4]]
print("cores",len(rows),"with d not dividing 2h:",len(nd),"of which locally admissible E exists:",sum(1 for r in nd if r[5]>0))

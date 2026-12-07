#!/usr/bin/env python3
# Signed: Thing 2. Independent exact factor-and-ratio check of the homogeneous profiles.
from fractions import Fraction
from math import isqrt
import json,sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 65535
sieve=bytearray(B+1)
ps=[]
for p in range(2,B+1):
    if sieve[p]:
        continue
    ps.append(p)
    if p*p<=B:
        sieve[p*p::p]=b'\1'*((B-p*p)//p+1)

def factor(n):
    for r in ps:
        if r*r>n:
            break
        e=0
        while n%r==0:
            n//=r
            e+=1
        if e:
            yield r,e
    if n>1:
        yield n,1

counts=dict.fromkeys(('residuePairs','denominatorProfile','zeroExtraPrime','oneExtraPrime','ratioMatches'),0)
for p in ps:
    if p<29 or p%3!=2:
        continue
    for D in range(5,isqrt(p//2)+1,6):
        if 2*D*(D+1)>p or D*p%4!=3:
            continue
        h=(D*p-1)//2
        F=dict(factor(h))
        counts['residuePairs']+=1
        e=F.pop(3)
        if e not in (1,2):
            continue
        missing=2-e
        compulsory={r:a for r,a in F.items() if r%3==1}
        if len(compulsory)>missing or any(a>2 for a in compulsory.values()):
            continue
        if any(a!=2 for r,a in F.items() if r%3==2):
            continue
        counts['denominatorProfile']+=1
        counts['oneExtraPrime' if missing else 'zeroExtraPrime']+=1
        R=Fraction(2*h-D,h)*Fraction(9,13)
        for r in F:
            if r%3==2:
                R*=Fraction(r*r,r*r+r+1)
        if not missing:
            hit=R==1
        else:
            t=isqrt(R.denominator)
            hit=(t%3==1 and t>=2 and t*t==R.denominator and R.numerator==t*t+t+1
                 and (not compulsory or t in compulsory))
        if hit:
            counts['ratioMatches']+=1
            print("RATIO MATCH",D,p,h,2*h-D,R.numerator,R.denominator)
print(json.dumps(dict(cap=B,counts=counts),separators=(',',':')))

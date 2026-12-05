"""Condition on the least omitted prime and bound the last base of a 202-base solution."""
from math import gcd, prod, isqrt
from pathlib import Path
from runpy import run_path
b=run_path(str(Path(__file__).with_name('forced-square.py')))
prime,F,I=[b[n] for n in ('is_prime','phi3','indices')]
L=[q for q in range(11,11000) if prime(q) and q%3==2 and q not in (23,41)]
def upper(n,d):
    assert n<d
    return (n+isqrt(n*n+4*n*(d-n)))//(2*(d-n))
def residue(W):
    h=prod(W);S=prod(map(F,W));M=S//gcd(7,S)
    return -3*pow(h*h,-1,M)%M
cases=[0,0]
for j in range(147):
    l=L[:j]+L[j+1:]
    a,b=I(l[:202])
    if a<=b:
        cases[0]+=1
        continue
    c,d=I(l[:201])
    k=upper(c,d)
    alt=l[202]
    fixed=set(l[:j]) | {q for q in l[:202] if a*q*q*F(alt)<=b*alt*alt*F(q)}
    assert k**(2*(202-len(fixed)))<residue(fixed)
    cases[1]+=1
print('147 first-omission cells, abundance and residue exclusions',cases)
W=L[:147]
R=residue(W)
xmin=isqrt(R)+(isqrt(R)**2<R)
a,b=I(L[:200])
# The 201st prime t and the final prime z are both >=t.
def index(t): return a*F(t)**2>b*t**4
assert not index(9403)
coarse=(xmin-1)//(9402**54)+1
print('coarse final-prime lower bound',coarse)
# Improve the ceiling on the 201st prime by inserting the huge last-prime bound.
assert a*F(4702)*F(coarse) < b*4702**2*coarse**2
other=1
for j in range(148,202):
    # First j-1 maximal; next 202-j (through 201) all >= t; final >= coarse.
    a,b=I(L[:j-1])
    count=202-j
    lo,hi=1,4702
    while hi-lo>1:
        t=(lo+hi)//2
        if a*F(t)**count*F(coarse)>b*t**(2*count)*coarse**2:lo=t
        else:hi=t
    assert a*F(hi)**count*F(coarse)<=b*hi**(2*count)*coarse**2
    other*=lo
z=(xmin-1)//other+1
print('refined last-prime lower bound',z)
print('digits',len(str(z)))

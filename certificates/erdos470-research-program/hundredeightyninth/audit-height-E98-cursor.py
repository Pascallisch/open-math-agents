"""Independently optimize the two integer cost prefixes by a monotone cursor."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
from hashlib import sha256
import sys
sys.set_int_max_str_digits(0)
A,B=[list(map(int,row.split())) for row in Path(sys.argv[1]).read_text().splitlines()]
assert len(A)==len(B)==480

def tables(P,e,odd):
    w=1;v=F(1);indices=[v];costs=[w]
    for p in P:
        v*=F(p,p-1);indices.append(v)
        w*=p**e;costs.append(w//(p**3 if odd else 1))
    return indices,costs

X,C=tables(A,4,True);Y,D=tables(B,2,False)
limit=F(2*10**1612-1,10**1612)
b=len(B);best=None
for a in range(2,len(A)+1):
    if X[a]*Y[b]<=limit:continue
    while b and X[a]*Y[b-1]>limit:b-=1
    c=C[a]*D[b]
    if best is None or (c,a,b)<best:best=(c,a,b)
assert best
U,a,b=best
assert C[-1]>U and D[-1]>U
# Convert U to the least compatible q by an independent rounding convention.
q=isqrt((U+7)//14)-3
while 14*(q+3)**2-7<U:q+=1
C0=U*q*(q+2)**2
print('refined selected counts',a,b,'last selected primes',A[a-1],B[b-1])
print('U,q,C digit floors',*[len(str(z)) for z in (U,q,C0)])
print('integer floor hashes',*[sha256(str(z).encode()).hexdigest() for z in (U,q,C0)])

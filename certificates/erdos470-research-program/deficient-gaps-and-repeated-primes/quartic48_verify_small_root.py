"""Verify the 1,400-block no-root certificate. Only the Python standard library is used."""
import gzip
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)
certificate=json.loads(Path('quartic48-small-root-1400.json').read_bytes())
H=certificate['H'];A=certificate['A'];B=certificate['step'];c=certificate['center']
X=certificate['X'];M=certificate['M'];coeff=certificate['coeff'];m=certificate['m']
assert m==1 and X==10**8100 and B==4*3**691
assert 0<=c<B and c%4==0 and c%3==0 and (6*c*c-8*c-12)%3**691==0
assert (12*c-8)%3 and A%3**690==0 and A%3**691
bases=[]
with gzip.open('quartic48-split-h2000.jsonl.gz','rt') as source:
    for row in source:
        p,e,_=json.loads(row)
        if e!=2:continue
        assert all(p%d for d in range(2,isqrt(p)+1))
        if bases:assert p>bases[-1]
        bases.append(p)
        if len(bases)==1400:break
assert len(bases)==1400 and bases[-1]==181201
assert prod(bases)**2==H and prod(p*p+p+1 for p in bases)==A
A0=A//3**690
assert H*A0==M and gcd(H,A0)==gcd(B,M)==1 and coeff[2]==1
assert all((B*B*coeff[i]-v)%H==0 for i,v in enumerate([c*c-5,2*c*B,B*B]))
assert all((9*B*B*coeff[i]-v)%A0==0 for i,v in enumerate([(3*c-2)**2-22,6*B*(3*c-2),9*B*B]))
# At a modular root z, each of these four basis polynomials is divisible by M.
basis=[[M,0,0,0],[0,M,0,0],[*coeff,0],[0,*coeff]]
signed=[]
for vector in certificate['combos']:
    assert len(vector)==4
    row=[sum(v*P[j] for v,P in zip(vector,basis)) for j in range(4)]
    assert any(row) and sum(abs(a)*X**i for i,a in enumerate(row))<M
    signed.append(row)
def evaluate(row,z,l):
    return sum((a%l)*z**i for i,a in enumerate(row))%l
witness=next(l for l in (17,19,23,29,31,37,41,43,47,53,59,61,67,71)
             if all(any(evaluate(row,z,l) for row in signed) for z in range(l)))
assert certificate['roots']==[]
U=c+B*X;T=U*U-5;N=T*(U+1)*(3*U+5)
print('bases',len(bases),'largest',bases[-1],'H digits',len(str(H)),'A digits',len(str(A)))
print('v3(A)',690,'step 4*3^691','X=10^8100','M digits',len(str(M)))
print('short integer polynomials',len(signed),'modulus with no common root',witness)
print('individual roots',[[z for z in range(witness) if not evaluate(row,z,witness)] for row in signed])
print('U cutoff digits',len(str(U)),'N cutoff digits',len(str(N)),'T/H quotient cutoff digits',len(str(T//H)))

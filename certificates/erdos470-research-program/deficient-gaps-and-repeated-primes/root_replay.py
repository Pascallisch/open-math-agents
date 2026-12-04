"""Independent replay from the named factors and two short-polynomial vectors."""
from pathlib import Path
from math import prod,gcd
import json,sys
from sympy import isprime
sys.set_int_max_str_digits(0)
cert=json.loads(Path(sys.argv[1]).read_text())
bases=list(map(int,Path(__file__).with_name('fixed-bases.txt').read_text().split()))
assert len(set(bases))==len(bases)==1400 and all(isprime(p) for p in bases)
H=prod(bases)**2; A=prod(p*p+p+1 for p in bases)
B=4*3**691;c=cert['center'];X=10**8100
M=H*(A//3**690)
assert H==cert['H'] and A==cert['A'] and M==cert['M'] and B==cert['step']
assert 0<=c<B and c%4==0 and (6*c*c-8*c-12)%3**691==0 and (12*c-8)%3!=0
assert A%3**690==0 and A%3**691!=0 and gcd(H,A)==1 and gcd(M,B)==1
f=cert['coeff']
assert len(f)==3 and f[2]==1
def poly(a,x):return sum(v*x**i for i,v in enumerate(a))
# Three evaluations at consecutive nodes give coefficient congruences since
# both moduli are odd. Choose -1,0,1 to check signs independently.
for x in (-1,0,1):
    U=c+B*x
    assert (poly(f,x)*B*B-U*U+5)%H==0
    assert (9*B*B*poly(f,x)-(3*U-2)**2+22)%(A//3**690)==0
rows=[]
for a,b,v,w in cert['combos']:
    coeff=[a*M+v*f[0],b*M+v*f[1]+w*f[0],v+w*f[1],w]
    assert sum(abs(c)*X**j for j,c in enumerate(coeff))<M
    rows.append({n for n in range(17) if poly(coeff,n)%17==0})
assert rows==[{11},{14}]
u=c+B*X
print('roots modulo 17',rows,'digits at cutoff U,N',len(str(u)),len(str((u*u-5)*(u+1)*(3*u+5))))

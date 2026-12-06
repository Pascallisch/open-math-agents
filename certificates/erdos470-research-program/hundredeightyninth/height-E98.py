"""Exact unrestricted-rank height floor on the E=98, J=0 branch."""
from math import isqrt, prod
from hashlib import sha256
from sympy import primerange, factorint, isprime, jacobi_symbol
import sys
sys.set_int_max_str_digits(0)
N=480

def classes(refined):
    B,A=[],[]
    for p in primerange(7,200001):
        if p%8 not in (1,7):continue
        ban=p%3==1
        if refined and not ban:
            F=p*p+p+1
            if F%49==0:ban=True
            else:
                fs=factorint(F)
                assert prod(r**e for r,e in fs.items())==F and all(isprime(r) for r in fs)
                ban=any(int(jacobi_symbol(14,r))<0 for r in fs)
        T=A if ban else B
        if len(T)<N:T.append(p)
        if len(A)==len(B)==N:break
    assert len(A)==len(B)==N
    return A,B

def prefix(P):
    a=b=1;out=[(1,1)]
    for p in P:a*=p;b*=p-1;out.append((a,b))
    return out

def optimize(A,B,num,den):
    X,Y=prefix(A),prefix(B);best=None
    for a in range(2,N+1):
        x,y=X[a];lo,hi=0,N+1
        while lo<hi:
            b=(lo+hi)//2;z,w=Y[b]
            if den*x*z>num*y*w:hi=b
            else:lo=b+1
        if lo>N:continue
        b=lo
        cost=x**4//A[a-1]**3*Y[b][0]**2
        if best is None or (cost,a,b)<best:best=(cost,a,b)
    C,a,b=best
    # Any count larger than N already exceeds this cost by itself.
    assert X[N][0]**4//A[-1]**3>C and Y[N][0]**2>C
    s=(C+7+13)//14
    q=isqrt(s-1)+1-3
    assert 7*(2*(q+2)**2-1)<C<=7*(2*(q+3)**2-1)
    return C,q,a,b

A,B=classes(False)
U,q,a,b=optimize(A,B,1999,1000)
assert q>10**1613
print('baseline relaxed counts',a,b,'q digits',len(str(q)))
# For q > 10^1613, 8(q+4)/(2(q+3)^2-1) < 4/q < 10^-1612.
A,B=classes(True)
num,den=2*10**1612-1,10**1612
U,q,a,b=optimize(A,B,num,den)
C=U*q*(q+2)**2
print('refined last generated primes',A[-1],B[-1])
print('refined selected counts',a,b,'last selected primes',A[a-1],B[b-1])
print('U,q,C digit floors',*[len(str(z)) for z in (U,q,C)])
print('integer floor hashes',*[sha256(str(z).encode()).hexdigest() for z in (U,q,C)])

from sympy.ntheory.modular import crt
for n,ell in ((3,3),(7,29),(11,1123)):
    assert isprime(ell) and jacobi_symbol(14,ell)==-1
    assert sum(pow(7,j,ell) for j in range(n))%ell==0
assert isprime(2801) and sum(7**j for j in range(5))==2801
r343=[z for z in range(343) if (2*(z+3)**2-1)%343==0]
r2801=[z for z in range(2801) if (2*(z+2)**2-7)%2801==0]
r0=sorted(int(crt((6,343,2801),(5,a,b))[0]) for a in r343 for b in r2801)
assert r0==[795125,1266407,2610173,3081455]
print('7-exponent 4 CRT modulus',6*343*2801,'residues',r0)

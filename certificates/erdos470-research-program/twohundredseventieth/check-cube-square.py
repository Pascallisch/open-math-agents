"""Check the exact coefficient gap and concrete abundant cube/square controls."""
import sympy as sy
from math import isqrt
from collections import Counter
from itertools import combinations

x,d,h,k,E=sy.symbols("x d h k E")
W=d*(x**4-1)-h*(x**3+x*x+x+1)
L=d+h*(x*x+x+1)
F=sy.Poly(2*k*(W+2*L)-k*k-4*L**2,x)
assert F.nth(4)==2*d*k-4*h*h
assert F.nth(3)==-2*h*k-8*h*h
for a in range(1,7):
    assert sy.expand((x-1)*(d+h*sum(x**i for i in range(a))))==(h*x**a+d*(x-1)-h).expand()

# Select arbitrary A with true divisor sums, no cofactor model or inferred primality.
limit=6000
S=[0]*(limit+1)
for j in range(1,limit+1,2):
    for A in range(j,limit+1,2*j):
        S[A]+=j
counts=Counter()
for p,q in combinations(list(sy.primerange(3,58)),2):
    for A in range(1,limit+1,2):
        if A%p==0 or A%q==0:
            continue
        N=A*p**3*q*q
        d0=2*A-S[A]
        W0=S[A]*(1+p+p*p+p**3)
        L0=2*A*p**3-W0
        E0=W0*(1+q+q*q)-2*N
        h0=d0*p-2*A
        if min(d0,h0,L0,E0)<=0:
            continue
        assert W0==d0*(p**4-1)-h0*(p**3+p*p+p+1)
        assert L0==d0+h0*(p*p+p+1)
        assert 2*A*(p-1)>h0*q
        D=(W0+2*L0)**2-4*L0*(L0+E0)
        k0=W0+2*L0-isqrt(D)
        assert isqrt(D)**2==D and 4*L0*E0==2*k0*(W0+2*L0)-k0*k0-4*L0*L0
        counts['all positive cases']+=1
        if A*q*15>=p**3:
            counts['first error scale']+=1
            assert h0<8*d0*d0
            if E0<=p*p:
                counts['first error scale and small E']+=1
assert counts['first error scale']>0
print('Exact quartic and cubic coefficients:',F.nth(4),F.nth(3))
print('Exact true divisor-sum controls:',dict(counts))

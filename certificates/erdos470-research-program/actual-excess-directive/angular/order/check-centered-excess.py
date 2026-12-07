"""Exact tests of the affine coefficient and finite effective-mean estimate."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def multiply(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def polynomial_product(factors):
    value = [F(1)]
    for term in factors:
        value = multiply(value,term)
    return value


def affine(weights, beta, s):
    r=len(weights)
    alpha=[s/x for x in weights]
    v2=sum(x*y for x,y in combinations(weights,2))
    M=v2-sum(x*x*b for x,b in zip(weights,beta))
    marks=list(zip(beta,alpha))
    p=polynomial_product(marks)
    augmented=polynomial_product([(b+1,a) for b,a in marks])
    delta=[x-y for x,y in zip(augmented,p)]
    lhs=multiply([-M,s],delta)
    lhs=[v-(p[j] if j<len(p) else 0) for j,v in enumerate(lhs)]
    assert all(v==0 for v in lhs[r-1:])
    z=[w*(b+F(1,2)) for w,b in zip(weights,beta)]
    mean=sum(w*x for w,x in zip(weights,z))
    variance=sum(w*(x-mean)**2 for w,x in zip(weights,z))
    expected=prod(alpha)/s**2*(variance-(1-sum(w**3 for w in weights))/12)
    assert lhs[r-2]==expected


def finite(core, primes, heights):
    r=len(primes)
    def sigma(n):
        return sum(d for d in range(1,n+1) if not n%d)
    D=2*core-sigma(core)
    S=F(sigma(core),D)
    T=prod(p**h for p,h in zip(primes,heights))
    sigma_T=prod(sum(p**i for i in range(h+1)) for p,h in zip(primes,heights))
    E=sigma(core)*sigma_T-2*core*T
    b=[p-1+F(1,sum(p**j for j in range(h))) for p,h in zip(primes,heights)]
    Y=(sum(b)-comb(r,2))/r**2
    y=[r*Y+i for i in range(r)]
    gap=sum(x*x-z*z for x,z in zip(b,y))
    C=b[-1]
    curvature=(2*C+1)/(C*C*(C+1)**2)
    assert sum(b)==sum(y) and Y>0
    assert gap>F((r-1)*(r-2)*(3*r+1),12)
    assert gap>F(r*r*(r-2)+(r%2),4)
    assert F(E,D*T)>=S/Y-1+S*(1+1/Y)*curvature*gap/2
    if Y<=S:
        assert F(E,core*T)>=curvature*gap>F((r-1)*(r-2)*(3*r+1),6)/(C+1)**3
    return Y<=S


affine_count=0
for r in range(2,8):
    for t in range(1,8):
        raw=[(j*t+3)%11+1 for j in range(r)]
        weights=[F(x,sum(raw)) for x in raw]
        for b in (0,1,5):
            affine(weights,[F(j*j-b,t+2) for j in range(r)],F(t+1,2))
            affine_count+=1
finite_count=lower_count=0
for primes in combinations((5,7,11,13,17,19),3):
    for heights in product((1,2,4),repeat=3):
        for core in (1,9,27,3**5):
            lower_count+=finite(core,primes,heights)
            finite_count+=1
assert 0<lower_count<finite_count
print('affine coefficient identities checked:',affine_count)
print('finite integer controls:',finite_count,'at/below effective threshold:',lower_count)

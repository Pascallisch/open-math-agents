"""Exact positivity and congruence checks for the finite surviving exponent patterns."""
import sys
from functools import lru_cache
from math import gcd,lcm
from pathlib import Path
from sympy import Poly, QQ, divisor_sigma, factorint, invert, isprime, symbols
sys.path.insert(0,str(Path(__file__).resolve().parent))
from finite import survivors
x=symbols('x')

def numerator(poly):
    den,p=poly.clear_denoms(convert=True)
    return int(den),[int(t) for t in p.all_coeffs()]

def evaluate(coeff,n):
    result=0
    for a in coeff:result=result*n+a
    return result

@lru_cache(None)
def pair(d,a,b):
    f=Poly(x**a*(x+d)**b,x,domain=QQ)
    g=Poly(sum(x**i for i in range(a+1))*sum((x+d)**j for j in range(b+1)),x,domain=QQ)
    half=-invert(f,g)/2
    A=Poly(half,x,domain=QQ)
    S=Poly(invert(g,f),x,domain=QQ)
    assert f*(2*A)-g*S==-1
    return A,S

def screen(E,d,a,b):
    R,S=pair(d,a,b)
    for candidate in (R,S,2*R-S):
        if candidate.LC()<0:
            assert all(c<=0 for c in candidate.shift(1).all_coeffs())
            return 'sign on positive inputs'
    # For the E=2 comparison, 2A−S must be positive. If this polynomial
    # vanishes identically, eventual u guarantees σ(A)<2A.
    if (2*R-S).is_zero:return 'zero deficiency'
    (den,A),(ds,B)=numerator(E*R),numerator(E*S)
    for ell in sorted(set(factorint(den*ds))|{2,3,5,7,11,13}):
        # Numerical factor exclusion is for u and v larger than this ell.
        mod=int(ell)**max(int(factorint(den).get(ell,0)),int(factorint(ds).get(ell,0)))
        if ell==2:mod*=16
        else:mod*=ell
        if mod>250000: continue
        ok=False
        for u in range(mod):
            if u%ell==0 or (u+d)%ell==0:continue
            z=evaluate(A,u);w=evaluate(B,u)
            if z%gcd(den,mod) or w%gcd(ds,mod):continue
            if ell==2:
                if (z//(den&-den))%2==0: continue
                a8=(z//(den&-den))*pow(den//(den&-den),-1,8)%8
                sigma4=(w//(ds&-ds))*pow(ds//(ds&-ds),-1,4)%4
                if sigma4%2 and a8!=1:continue
                if sigma4==2 and a8%4!=1:continue
            ok=True;break
        if not ok:
            for exceptional in (ell,ell-d):
                if not isprime(exceptional) or not isprime(exceptional+d):continue
                z=E*R.eval(exceptional)
                w=E*S.eval(exceptional)
                assert (z.q!=1 or z<=0 or int(z)%2==0 or gcd(int(z),exceptional*(exceptional+d))!=1
                        or w.q!=1 or divisor_sigma(z)!=w)
            return 'mod '+str(ell)
    return 'OPEN '+str((R.as_expr(),S.as_expr()))
if __name__=='__main__':
    for E in range(1,31):
        print('E',E)
        for triple in survivors(E):
            if E%2 and (triple[1]%2 or triple[2]%2):continue
            print(triple,screen(E,*triple),flush=True)

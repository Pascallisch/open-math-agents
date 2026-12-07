"""Reconstruct the bounded-offset row identity symbolically at each residue."""
from sympy import symbols, expand
s,a,b,x,m,n = symbols('s a b x m n', integer=True)
for d in (1,2):
    p = 3*(s-x)+d
    u,z = p+3*a,p+3*a+3*b
    weights=(1,p,u,z,p*u,p*z,u*z)
    digits=(d*(2*a+b),
            s-x+a+d+(d-1)*b-3*b*n,
            s-x+d*(a+b)-3*(a+b),
            s-x-3*a*m,
            s-x+a+b+d-2-n,
            s-x+a+n-m,
            s-x+1+m)
    assert expand(sum(w*c for w,c in zip(weights,digits))-p*u*z)==0
print('Two symbolic identities in independent S,x,A,B,n,m passed.')
for offsets,coeffs in [((-8,-2,10),(8,s-24,s-15,s-9,s,s,s-1)),
                        ((-10,2,8),(20,s-8,s-10,s-28,s,s,s-1))]:
    p,u,z=(3*s+c for c in offsets)
    assert expand(sum(w*c for w,c in zip((1,p,u,z,p*u,p*z,u*z),coeffs))-p*u*z)==0
print('Both explicit first-level identities passed.')

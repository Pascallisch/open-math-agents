"""Exact finite exceptional bases in the odd E dominant p^2 norm criterion."""
from math import isqrt,gcd
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def sigma(M):return sum(d+(M//d if d*d!=M else 0) for d in range(1,isqrt(M)+1) if M%d==0)
for E in (3,9,27,81):
    scanned=squares=0
    for p in range(5,E-3,2):
        if not prime(p):continue
        F=p*p+p+1
        # The unbounded p>=E-3 case forces C=1; for these E values
        # even C=1 is impossible by the inert prime 3 on the norm equation
        # and 3 not dividing M. Check only C>=3 in the exceptional p range.
        for C in range(3,(2*p*p+p*E-1)//F+1,2):
            scanned+=1
            g=F*C-p*E
            if g<=0 or g%2:continue
            M=g//2
            if M%3==0 or M%p==0 or M%2==0 or isqrt(M)**2!=M:continue
            assert M<p*p
            squares+=1
            assert sigma(M)!=p*p*C-(p-1)*E,(E,p,C,M)
    print('E',E,'exceptional pairs checked',scanned,'square possibilities before sigma test',squares)

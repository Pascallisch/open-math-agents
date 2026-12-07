from math import isqrt
from fractions import Fraction
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
cases=[('trap',H,S),('square',H*p*p,S*(p*p+p+1))]
primes=[n for n in range(2,2000) if all(n%d for d in range(2,isqrt(n)+1))]
assert len(primes)==303
for name,h,sig in cases:
    A=104*sig;B=105*h;d=B-A;Dr=Fraction(1);Dk=Fraction(1);empty=[]
    for i,ell in enumerate(primes):
        rs=set();ks=set()
        for r in range(1,ell):
            x=(d*pow(r,4,ell)-A*sum(pow(r,j,ell) for j in range(4)))%ell
            W=(B*(A-157)+157*d*r)%ell
            N=(B*pow(r,4,ell)-157)%ell
            if x:
                if N==x:continue
                rs.add(r);ks.add(W*pow(x,-1,ell)%ell)
            elif W==0 and N==0:
                rs.add(r);ks.update(range(ell))
        if not rs or not ks:empty.append(ell)
        if i<13:
            Dr*=Fraction(len(rs),ell);Dk*=Fraction(len(ks),ell)
    assert not empty
    print(f'{name} primes={len(primes)} empty_wheels={empty} direct_fraction={float(Dr):.12g} inverse_fraction={float(Dk):.12g}')

from math import isqrt,gcd
from fractions import Fraction as F

def divs(n):
    return sorted({v for j in range(1,isqrt(n)+1) if n%j==0 for v in (j,n//j)})

def check(A,h):
    ds=divs(A);sig=sum(ds);s=(sig-A)//h;D=(2*A-sig)//h
    assert A%h==sig%h==0
    b=1
    for p in ds[:-1]: b|=b<<p
    X=[k for k in range(s+1) if b>>(h*k)&1]
    g=max(set(range(s//2+1))-set(X),default=-1)+1
    gap=max(y-x for x,y in zip(X,X[1:]))
    print('A,h,normalized deficiency,radius,gap',A,h,D,g,gap)
    return b,X,s,D,g,gap

b,X,s,D,g,gap=check(675,5)
assert g==0 and s==113 and D==22 and X==list(range(114)) and not b>>2&1
assert 5 in divs(675) and 25 in divs(675)
assert sum(divs(675*11))-2*675*11==30
b,X,s,D,g,gap=check(11907,21)
assert g>0 and 11907//21>=20*g*gap
assert sum(divs(11907*5))-2*11907*5>=21*g

# Additional direct check of the algebraic saturation curves on finite residues.
for s in range(4,501):
    for d in range(4,40):
        if (s+d)%2==0:continue
        for p in range(s+2,s+11):
            if p%2==0:continue
            for q in range(p+2,p+13,2):
                got=F(2*s+d,s+d)*F(p,p-1)*F(q,q-1)>2
                if got:assert d==4 and q==s+d and p==s+2
print('Normalized complete and partial lattice controls, and all literal two-escape margin checks passed')

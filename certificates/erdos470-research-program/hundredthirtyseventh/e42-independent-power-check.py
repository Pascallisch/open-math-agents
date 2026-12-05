"""Independent elementary Euler and order checks of the moving-family screen."""
from math import isqrt,prod,gcd
L=sum(43**j for j in range(5))
assert L==3500201 and all(L%d for d in range(2,isqrt(L)+1))
assert L-1==2**3*5**2*11*37*43
out=[]
for q in (103,757):
    assert all(q%d for d in range(2,isqrt(q)+1))
    c=(-7*pow(15*q*43**4,-1,L))%L
    assert pow(c,(L-1)//2,L)==1
    out.append((q,c,pow(c,(L-1)//4,L)))
assert out==[(103,194833,1),(757,2324528,L-1)]
H=43**2*83**2*509**2
q=757
S=(q+1)*prod(sum(p**k for k in range(5)) for p in (43,83,509))
assert 13*S-15*q*H**2-7==-12232993555911452239984918668
assert gcd(q*H**2,S)==gcd(105,S)==1
print(out,'exact arithmetic rejection independently checked')

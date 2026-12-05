"""Exact integer polynomial and allowable-row checks."""
from fractions import Fraction as F
from math import prod

# Degree at most six. Checking seven points proves the stated polynomial
# identities, independent of the primality of the affine expressions.
for m in range(11,18):
    p,q,r=ps=(3*m-4,3*m-2,3*m+2)
    hi=3*m+4
    assert (m-1)*p*q*hi-m*(p-1)*(q-1)*(hi-1)==-(m-1)*(3*m-32)<0
    assert (m-1)*p*(q+1)*(r+1)-m*(p-1)*q*r==-3*m*m+25*m-12<0
    packets=(
        ((1,2,2),{(0,0,2):m,(0,1,0):m+3,(0,2,1):6,(1,0,0):2*m-3,(1,1,0):m+9},
            180*m**3-24*m*m-232*m+126),
        ((2,1,2),{(0,0,1):2*m-3,(0,1,1):m+6,(1,0,0):m+3,(1,0,2):2,(1,1,1):7,(2,0,0):9},
            252*m**3-108*m*m-376*m+182),
        ((2,2,1),{(0,0,0):m-4,(0,0,1):2*m-3,(0,1,1):m+5,(0,2,0):m-11,(1,1,1):6,(2,1,0):8},
            396*m**3-996*m*m+824*m-234),
    )
    for corner,rows,pol in packets:
        excess=(2*m-2)*prod(sum(u**j for j in range(e+1)) for u,e in zip(ps,corner))-2*m*prod(u**e for u,e in zip(ps,corner))
        assert excess==pol>0
        assert all(0<=c<=2*m-2 and c!=m-1 and v!=corner and all(a<=b for a,b in zip(v,corner)) for v,c in rows.items())
        assert excess==sum(c*prod(p**a for p,a in zip(ps,v)) for v,c in rows.items())
assert F(8,9)*F(23,22)*F(29,28)*F(31,30)<1
print("two saturation polynomials, three exact excess identities, m=9 control: PASS")

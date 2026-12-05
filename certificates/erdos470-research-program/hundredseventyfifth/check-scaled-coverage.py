"""Exact interval controls and independent numerical values for the seed application."""
from fractions import Fraction
from math import gcd,isqrt

H=906465; S=786975; M=H+S; D=H-S; W=S-183;g=210
qmin=786803
assert qmin==min(q for q in range(W+1,S+1) if all(q%i for i in range(2,isqrt(q)+1)))
assert sum(all(q%i for i in range(2,isqrt(q)+1)) for q in range(W+1,S+1))==15
C1=M+qmin*S;L=C1//g*g;l=L//g
assert (L,l)==(619195984260,2948552306) and L>2*H
assert gcd(2*H,M)==210 and all(x>L for x in (619262090265,619304586915,619318752465,619261184220))
x=Fraction(D*(qmin-1)-M,2*H*(qmin-1))
L8=(l+1)*sum(x**i/i for i in range(1,9))
assert 0<x<1 and int(L8)+1==201035502
print("seed C1,L,l,first allowed endpoint:",C1,L,l,l+1)
print("exact first-failure rank threshold:",int(L8)+1)

# A direct sumset of artificial row digits; independent of row-join proof.
n=0
for l0 in range(1,14):
    for r in range(2,l0+2):
        for a in range(1,5):
            bits=1;total=0
            for j in range(a+1):
                p=r**j;before=bits
                bits=0
                for z in range(l0+1):
                    bits|=before<<(p*z)
                total+=l0*p
            assert bits==(1<<(total+1))-1
            n+=1
print("direct exact scaled-digit controls:",n)

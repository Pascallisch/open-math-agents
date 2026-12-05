"""Exact 16-entry square-class table for the first failed fold."""
from fractions import Fraction as F
from math import gcd
from collections import defaultdict
X=906465
W0=X*393401*393403
S=1693440
A=2*X//210
B=S//210
assert (A,B)==(8633,8064)
assert gcd(2*X,S)==210 and gcd(A,B)==1 and pow(A,-1,B)==5513
classes=defaultdict(set)
for v in range(B):
    if gcd(v,B)!=1:continue
    cls=(v%8,v%3,'+' if pow(v,3,7)==1 else '-')
    classes[cls].add(A*v%168)
assert len(classes)==16
for cls,ks in sorted(classes.items()):
    assert len(ks)==3
    k=min(ks)
    D=210*k
    bound=F(D*(W0-D-183),4*W0)
    assert F(105*k,2)-bound < F(1,2)
    assert (2*(X-(S-X))*W0+183*X)<X*W0
    print(cls,'k residues',sorted(ks),'first',k,'remaining primes ≥',(105*k+1)//2)
assert classes[1,1,'+']=={65,113,137}
assert (105*65+1)//2==3413
assert (S-X)*393401*393403//2 > 60898145508610371
assert (A*5513-1)%B==0 and 5513%3==2
# Optional stronger modulus for a known exact residue or common exponent.
from math import lcm
assert lcm(32,6,6)==96
units=[v for v in range(B) if gcd(v,B)==1]
assert all(pow(v,96,B)==1 for v in units)
assert any(pow(v,48,B)!=1 and pow(v,32,B)!=1 for v in units)
for j in range(1,97):
    if 96%j:continue
    k=min(A*pow(v,j,B)%B for v in units)
    assert k%2==1 and (210*k)*(W0-210*k-183)>4*W0*((105*k+1)//2-1)
    print("perfect jth-power cofactor, gcd(j,96) =",j,"min k mod8064 =",k,"t ≥",(105*k+1)//2)

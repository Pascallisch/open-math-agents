"""Independent CRT/character checks and exact multiplicative rank lower bound."""
from fractions import Fraction as Q
from math import isqrt
A,B=2867,1984
assert A==47*61 and 3*B==2*48*62
assert pow(A,-1,B)==1083
mod20=[r for r in range(20) if A*r%20==17]
assert mod20==[11]
assert [r for r in range(9920) if r%B==1083 and r%20==11]==[5051]
assert pow(5051%31,15,31)==30
s=Q(48*62,A);n=A;k=0
for p in range(49,10000,2):
    if p%3!=1 or p==61 or any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    assert s<Q(3,2)*(1-Q(1,n))
    n*=p;s*=Q(p,p-1);k+=1
    if s>=Q(3,2)*(1-Q(1,n)):
        break
assert (k,p)==(465,7561)
print('first saturating support count 465, parity raises k to 466; dyadic modulus 2^472')

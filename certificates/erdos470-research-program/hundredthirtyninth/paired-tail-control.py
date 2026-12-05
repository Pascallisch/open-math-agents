"""Exactly verify a 6000-base far-tail control under the paired-offset theorem."""
from fractions import Fraction
from math import isqrt
Y,D,S,F,P,Q=315,6,624,3,109,2293
C=P*Q; Z=Y*C
L=S*(P+Q+1); W=L-2*F+1; H=D*C-L; T=S*(P+1)*(Q+1)
M=max(D,D*P-S)
assert (Z,H,L,W,T,M)==(78730155,150,1499472,1499467,157460160,30)
assert all(x%d for x in (P,Q) for d in range(2,isqrt(x)+1))
d=[u for u in range(1,Y+1) if Y%u==0]
assert d[-1]==Y and sum(d)==S and D==2*Y-S
a=1
for x in d[:-1]:a|=a<<x
assert [j for j in range(S-Y+1) if not(a>>j&1)]==[2,307]
assert S-Y-2*F+1>=2*P and Fraction(Q,P)<=min(Fraction(S-Y,2),Fraction(S,D))
lower=3000000
upper=3130000
pr=bytearray(b'\x01')*(upper+1);pr[:2]=b'\0\0'
for p in range(2,isqrt(upper)+1):
    if pr[p]:pr[p*p:upper+1:p]=b'\0'*((upper-p*p)//p+1)
tail=[p for p in range(lower,upper+1) if pr[p]][:6000]
assert len(tail)==6000 and tail[0]==3000017 and tail[-1]==3089633 and tail[0]>2*W
assert all(Z%p for p in tail)
small=tail[:3000];large=tail[3000:][::-1]
A=sum(small);delta=sum(large)-A
assert (A,delta)==(9067564530,135403838)
assert all(0<b-a<=W for a,b in zip(small,large))
assert H>=D and L-1>=H+1 and W+delta>=(M+1)*tail[0] and T-1>=(M+1)*tail[0]
cap=min(Fraction(L-1,M+1), Fraction(T-1,H+1))
assert all(Fraction(b,a)<=cap for a,b in zip(tail,tail[1:]))
# The first two are still deficient; the exact first-three excess is already
# sufficient, and including further fresh powers preserves/increases it.
from math import prod
p,q,r=tail[:3]
E2=T*(p+q+1)-H*p*q
E3=T*(p+1)*(q+1)*(r+1)-2*Z*p*q*r
assert E2==-405252339446430
assert E3==201388049148824504190 and E3>=2*(F+A)-1 and Z*p*q*r>F+A
print('q1 > 2*bare width:',p,'>',2*W,'; paired width:',W+delta)
print('6000 distinct fresh primes; E for first three:',E3,'>',2*(F+A)-1)
print('All hypotheses of full paired-offset semiperfection criterion checked.')

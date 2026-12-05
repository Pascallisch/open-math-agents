"""Exact seed, modular, rank-six and local-control verification."""
from fractions import Fraction
from math import gcd,prod,isqrt
from sympy import divisors,divisor_sigma,primerange,kronecker_symbol
W=1395;S=int(divisor_sigma(W));s=S-W
assert S==2496 and s==1101 and 2*W-S==294 and gcd(2*W,S)==6
bits=1
for d in divisors(W):
 if d<W:bits|=bits<<int(d)
missing=((1<<(s+1))-1)^bits
holes=[]
while missing:
 bit=missing&-missing;holes.append(bit.bit_length()-1);missing-=bit
assert len(holes)==62 and holes[:7]==[2,7,11,22,26,38,42]
assert all(b-a>=2 for a,b in zip(holes,holes[1:])) and 42 in holes
assert {x*x%13 for x in range(13)}=={0,1,3,4,9,10,12} and 11 not in {x*x%13 for x in range(13)}
assert [pow(11,j,13) for j in range(1,13)]==[11,4,5,3,7,12,2,9,8,10,6,1]
target=Fraction(465,416)
def saturation(ps):return prod((Fraction(p,p-1) for p in ps),start=Fraction(1))
assert saturation([43,47,53,59,67,71])<target
I5=saturation([43,47,53,59,61]); bound=target/(target-I5)
assert bound==Fraction(390795300,5295613) and 73<bound<74
assert 43%13 in (4,9) and 61%13 in (4,9)
assert [p for p in primerange(67,74) if p%3==1 and kronecker_symbol(p,13)==-1]==[67,73]
for P,es,expected in (([43,47,53,59,61,67],[1,2,2,2,2,1],65158795558943984),([43,47,53,59,61,73],[2]*6,40155808365499670600)):
 U=prod(p**a for p,a in zip(P,es));SU=prod((p**(a+1)-1)//(p-1) for p,a in zip(P,es))
 assert 416*SU-465*U-7==expected>0
assert Fraction(74,73)*saturation([43,47,53,59,61])<target
eligible=[int(p) for p in primerange(43,278) if p%3==1 and p%5!=4 and p%7!=6 and p%31!=30]
assert eligible==[43,67,73,103,127,151,157,163,193,211,241,271,277]
assert prod((Fraction(p+1,p) for p in eligible),start=Fraction(1))<target
q=2246281
assert all(q%d for d in range(2,isqrt(q)+1)) and q>42
assert q+1==2*29*38729
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (29,38729))
assert all(kronecker_symbol(-3255*q,p)==1 for p in (29,38729))
assert q%32==9 and q%13==11 and (q+1)%465==332 and (q+1-q)%7==1
R=416*(q+1)-465*q-7
assert R==-110067360 and 6*R+42==-660404118
print('seed hole count, first seven holes, gcd:',len(holes),holes[:7],gcd(2*W,S))
print('rank-six supports only: {43,47,53,59,61,67} or {43,47,53,59,61,73}; both excluded')
print('squarefree support ≥15; odd prime count required')
print('deficient split-output control q, normalized residual, actual excess:',q,R,6*R+42)

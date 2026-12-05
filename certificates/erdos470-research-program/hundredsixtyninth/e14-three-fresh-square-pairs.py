#!/usr/bin/env python3
"""Targeted fixed-core r²s² prefix inverse; integer/rational arithmetic."""
from fractions import Fraction as F
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def primes(lo,hi):return (n for n in range(lo,hi) if prime(n))
def ceilf(x):return -(-x.numerator//x.denominator)
A=5**2*7**4*89**2*97**4
S=sum(5**j for j in range(3))*sum(7**j for j in range(5))*sum(89**j for j in range(3))*sum(97**j for j in range(5))
assert (A,S)==(42091957098930025,62222717238639001)
lo=F(3*7026,2*7027);target=F(3,2);forbidden=3*5*7*89*97
assert F(S,A)*F(67**2+67+1,67**2)>target
assert F(S,A)*F(139,138)**2*F(7027,7026)<target
rceil=[];windows=[];clean=[];singletons=[];primeq=[];candidates=[]
for r in primes(71,139):
 if r in (89,97) or gcd(r*r+r+1,forbidden)>1:continue
 R=r*r+r+1;alpha=F(S*R,A*r*r)
 assert alpha<lo
 high=lo/(lo-alpha);rceil.append((r,ceilf(high)))
 for s in primes(r+1,ceilf(high)):
  if s in (89,97) or gcd(s*s+s+1,forbidden)>1:continue
  U=s*s+s+1;B=A*r*r*s*s;W=S*R*U
  if not lo<F(W,B)<target:continue
  windows.append((r,s))
  if gcd(B,W)!=1:continue
  clean.append((r,s));d=3*B-2*W;assert d>0
  q1,rem=divmod(2*W-7,d)
  if rem==0:singletons.append((r,s,q1))
  q=2*W//d+1
  if prime(q):primeq.append((r,s,q))
  if q>=7027 and q%24==19 and q%7==6 and q%5!=4 and (q+1)%49 and prime(q):
   candidates.append((r,s,q))
assert rceil==[(71,3605),(83,428),(101,223),(113,180),(131,148)]
assert len(windows)==48 and len(clean)==47 and (71,2801) in set(windows)-set(clean)
assert not singletons and not candidates
assert primeq==[(71,2939,12583),(71,2957,12263),(71,3191,9403),(71,3221,9151)]
# Actual abundant control: exact input/output factorizations and unique 7 output.
r,s,q=71,2939,7027
assert all(prime(x) for x in (3,5,7,89,97,r,s,q))
B=A*r*r*s*s;W=S*(r*r+r+1)*(s*s+s+1);N=3*B*q;SN=4*W*(q+1);E=SN-2*N
out={2:4,7:1,11:1,31:3,211:1,251:1,1321:1,2801:1,5113:1,8011:1,262321:1}
assert all(prime(l) for l in out) and prod(l**e for l,e in out.items())==SN
assert E==4854766384964001382551261566 and gcd(N,SN)==7 and E>0
assert q%24==19 and q%7==6 and (q+1)%49 and q%31==21
assert pow((-21*q)%31,15,31)==30
print('r and exact strict s ceilings:',rceil)
print('window pairs',len(windows),'gcd-clean',len(clean),'integer singletons',len(singletons),'repeated supplier candidates',len(candidates))
print('prime forced repeated q before residue filters:',primeq)
print('actual abundant control N',N,'E',E,'gcd',gcd(N,SN),'target E14 character at 31: -1')

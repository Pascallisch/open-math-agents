"""Exact checks for two alternate D=210 old-gap seeds."""
from math import gcd,prod,isqrt
from sympy import divisors,divisor_sigma,factorint,isprime
for W in (43785,483945):
 S=int(divisor_sigma(W));s=S-W;K=W//105
 assert W%105==0 and S==2*W-210 and gcd(2*W,S)==210 and S%4==0
 bits=1
 for d in divisors(W):
  if d<W:bits|=bits<<int(d)
 missing=((1<<(s+1))-1)^bits
 assert missing==(1<<2)|(1<<(s-2))
 assert (W+1)**105*(W+1)*(K-1)<W**105*((W+1)*(K-1)+W)
 z=K*(K-1)+1
 solutions=[]
 for d in divisors(z):
  p=K-1+int(d);q=K-1+z//int(d)
  if p<q and isprime(p) and isprime(q) and gcd(W,p*q)==1:solutions.append((p,q))
 assert not solutions
 print('W,S,K, factors, proper holes:',W,S,K,factorint(W),[2,s-2])
 print('two-singleton factor target',z,'factors',factorint(z),'solutions',solutions)
 print('old-gap + same-deficiency needs at least 106 fresh bases')

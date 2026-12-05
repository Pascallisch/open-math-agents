#!/usr/bin/env python3
"""Fixed y=3^7*7^3*19^3*13^4, all exterior exponents, exact integer replay."""
from math import prod,isqrt
from collections import Counter
blocks=((3,7),(7,3),(19,3),(13,4))
y=prod(r**e for r,e in blocks)
S=prod(sum(r**k for k in range(e+1)) for r,e in blocks)
D=2*y-S
assert (y,S,D)==(146952546135759,293904846080000,246191518)
def Q(p):return D*p*p-4*y*p+2*y
left=2*y//D+1;right=4*y//D+2
assert Q(left)<0 and Q(right)>=0
while right-left>1:
 m=(left+right)//2
 if Q(m)<0:left=m
 else:right=m
pmax=left
assert pmax==2387612 and Q(pmax)<0<=Q(pmax+1)
sieve=bytearray(b'\x01')*(pmax+1);sieve[:2]=b'\x00\x00'
for r in range(2,isqrt(pmax)+1):
 if sieve[r]:
  start=r*r;sieve[start::r]=b'\x00'*(((pmax-start)//r)+1)
counts=Counter(); failures=[]
for p in range(524309,pmax+1):
 if not sieve[p]:continue
 counts['primes']+=1
 for a in (1,2):
  h=y*p**a; sh=S*sum(p**k for k in range(a+1)); dh=2*h-sh
  if dh<=0:
   counts[f'a{a}_predecessor_nondef']+=1;continue
  counts[f'a{a}_predecessor_def']+=1
  for E in (6,18):
   q,rem=divmod(sh-E,dh)
   if rem==0 and q>p:failures.append(('singleton_q',p,a,q,E))
  q,rem=divmod(2*h,dh)
  if rem==0:
   counts[f'a{a}_integer_boundary']+=1;continue
  if q<=p:
   counts[f'a{a}_unordered']+=1;continue
  # When q is repeated and Hq deficient, it must be this integer.
  e2=sh*(q*q+q+1)-2*h*q*q
  if e2<=18:failures.append(('repeated_q',p,a,q,e2))
  counts[f'a{a}_q2_over_18']+=1
 # a>=3: y*p^3 is a proper predecessor and must be deficient.
 h=y*p**3;sh=S*(p**3+p*p+p+1);dh=2*h-sh
 if dh<=0:
  counts['tail_predecessor_nondef']+=1;continue
 den=D*p-2*y
 if den<=0:
  failures.append(('tail_unbounded_saturation',p));continue
 qlo=max(p+1,(sh-18+dh-1)//dh)
 qhi=(2*y*(p-1)-1)//den
 if qlo>qhi:
  counts['tail_empty']+=1;continue
 if qlo!=qhi:
  failures.append(('tail_multiple_q',p,qlo,qhi));continue
 counts['tail_one_q']+=1;q=qhi
 if q%2==0:
  counts['tail_even_q']+=1;continue
 # Upper saturation in p, with q a singleton, remains deficient.
 w1=S*p*(q+1)-2*y*(p-1)*q
 if w1>=0:failures.append(('tail_q1_not_deficient',p,q,w1))
 # First a>=3,b>=2 prefix is already abundant by >18.
 e2=sh*(q*q+q+1)-2*h*q*q
 if e2<=18:failures.append(('tail_q2_not_over_18',p,q,e2))
 counts['tail_odd_checked']+=1
print('fixed y,S,D,pmax:',y,S,D,pmax)
print('counters:',dict(counts))
print('failures:',failures)
assert not failures
assert counts['primes']==132063 and counts['tail_one_q']==82953
assert counts['tail_odd_checked']==41598 and counts['tail_even_q']==41355

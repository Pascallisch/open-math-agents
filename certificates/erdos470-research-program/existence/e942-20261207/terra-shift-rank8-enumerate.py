"""Finite independent enumeration: optional-631 shifted one-repeat rank-eight.

Exhausts Q=317^4*631*p^a*t1*t2*t3*t4*s with a>=2,
shifted T=317^4*631*p^a*t1*t2*t3*t4 satisfying
105T-104sigma(T)=1, and s=105T-158 prime. New prime bases >942.
No sorting assumption on repeated p relative to the four singleton bases.
"""
from itertools import combinations
from math import gcd,isqrt,prod
from collections import Counter
import json

def isprime(n):
 return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

g=317**4*631
sigg=sum(317**i for i in range(5))*632
B=104*sigg;C=105*g
num=B*947**4;den=(C-1)*946**4-num
assert den>0
cap=1+num//den
assert cap==1666
# sigma(H) <= sigma(G)*(cap+1)^4 for four singleton bases.
# p^a(c-a0*p)=b+1-p and the factor in parentheses is a positive integer.
bmax=B*(cap+1)**4
assert 947**10>bmax+1
primes=[p for p in range(943,cap+1) if p%3==1 and isprime(p)]
singles=[p for p in primes if gcd(p+1,105)==1]
assert len(primes)==49 and len(singles)==31
sigp={(p,e):sum(p**j for j in range(e+1)) for p in primes for e in (4,7)}
powp={(p,e):p**e for p in primes for e in (4,7)}
cnt=Counter();hits=[]
for row in combinations(singles,4):
 product=prod(row)
 output=prod(p+1 for p in row)
 H=g*product;b=B*output;c=C*product
 if c<=b:
  cnt['overabundant_four_singleton_prefixes']+=1
  continue
 cnt['deficient_four_singleton_prefixes']+=1
 for p in primes:
  if p in row:continue
  for e in (4,7):
   cnt['repeat_placements']+=1
   sig=sigp[p,e]
   if gcd(sig,105)!=1:
    cnt['fail_repeat_output_coprime_105']+=1;continue
   if (output*sig)%105!=83:
    cnt['fail_sigma_U_mod_105']+=1;continue
   pe=powp[p,e]
   U=product*pe
   if U%1664!=639:
    cnt['fail_U_mod_1664']+=1;continue
   cnt['full_exact_equation_tests']+=1
   if pe*(c-(c-b)*p)!=b+1-p:
    cnt['fail_shift_equality']+=1;continue
   T=H*pe
   assert 105*T-104*sigg*output*sig==1
   s=105*T-158
   hit={'repeat':p,'exponent':e,'singletons':row,'T':T,'s':s,
        's_prime':isprime(s) if s<10**12 else 'unproved'}
   hits.append(hit)
   cnt['shift_equalities']+=1
print(json.dumps({'cutoff':cap,'exponents':[4,7],
                  'repeat_prime_count':len(primes),'singleton_prime_count':len(singles),
                  'counts':dict(sorted(cnt.items())), 'hits':hits},indent=2))

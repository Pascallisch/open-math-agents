"""Exact rational bootstrap for the director's E8 precursor; no p sweep."""
from fractions import Fraction
from math import isqrt,prod
import json

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
PRIMES=[p for p in range(3,1001) if prime(p)]
cases=[('none',11,{3,7}),('5',47,{3,5,7}),
       ('5*11',167,{3,5,7,11}),('5*11*13',2147,{3,5,7,11,13})]
out=[]
for label,p0,excluded in cases:
 rounds=[]
 for _ in range(10):
  target=Fraction(2*(p0-2)**2,p0*p0-3*p0+1)
  index=Fraction(1);chosen=[]
  for ell in PRIMES:
   if ell in excluded:continue
   previous=index;chosen.append(ell);index*=Fraction(ell,ell-1)
   if index>target:break
  else:raise AssertionError('prime table exceeded')
  assert previous<=target<index
  P=prod(chosen);nextp=(3+isqrt(4*P+5))//2
  while nextp*nextp-3*nextp+1<P:nextp+=1
  nextp+=(11-nextp)%12
  rounds.append({'p_lower':p0,'rank_lower':len(chosen),
                 'largest_relaxed_base':chosen[-1],
                 'next_p_lower':nextp})
  if nextp<=p0:break
  p0=nextp
 rank=rounds[-1]['rank_lower']
 out.append({'palette_condition':label,'rounds':rounds,
             'nonfermat_omega_lower':rank//2})
assert [(x['rounds'][-1]['rank_lower'],x['nonfermat_omega_lower']) for x in out]==[(11,5),(27,13),(41,20),(62,31)]
# Symbolic precursor identities checked as integer polynomial evaluations;
# these samples do not assert the precursor equation itself.
for p in (11,23,47,59,71,83,107):
 M=p*p-3*p+1;t=p-2
 assert 2*(t*t)*(p*p+p+1)-2*p*p*M==8
 assert 4*M % (2*t-1)==(-1)%(2*t-1)
print(json.dumps({'bootstrap':out,'identity_controls':[11,23,47,59,71,83,107]},indent=2))

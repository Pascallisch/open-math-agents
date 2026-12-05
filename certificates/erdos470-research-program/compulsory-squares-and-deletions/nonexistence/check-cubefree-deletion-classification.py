#!/usr/bin/env python3
from math import isqrt,prod,factorial
from fractions import Fraction

# Exact constants in the mod-30 wheel proof.
assert sum((Fraction(5,4)**j)/factorial(j) for j in range(4)) > Fraction(516,155)
assert Fraction(1,3)+Fraction(8,31)+Fraction(8,1023)==Fraction(613,1023)<Fraction(2,3)
assert Fraction(48,31)*Fraction(43,20)==Fraction(516,155)
assert Fraction(32,15)*Fraction(1024,1023)<Fraction(43,20)
print('wheel rational constants verified; log 2 > 2/3')

# For P<1024, enumerate all possible least blocks P=p or p².
primes=[p for p in range(3,7000,2) if all(p%i for i in range(3,isqrt(p)+1,2))]
sur=[];count=0;maxQ=0
for p in primes:
 if p>=1024:break
 for a in (1,2):
  P=p**a
  if P>=1024:continue
  count+=1;SP=sum(p**i for i in range(a+1))
  Q=(2*P*SP-1)//(2*P-SP);maxQ=max(maxQ,Q)
  assert Q<7000
  bases=[r for r in primes if P<=r<=Q or P<=r*r<=Q]
  if prod(bases)>2*prod(r-1 for r in bases):sur.append((P,p,a,Q,bases))
assert count==181
assert [(P,p,a,Q) for P,p,a,Q,_ in sorted(sur)]==[(3,3,1,11),(5,5,1,14),(7,7,1,18),(9,3,2,46)]
print('least-block candidates checked:',count,'max Q bound',maxQ)
print('saturation survivors:',[(P,p,a,Q) for P,p,a,Q,_ in sorted(sur)])
expected=[3465,2107575,2252925,172136025];found=[];total_primitive=0
for P,p,a,Q,bases in sorted(sur):
 opts=[(r,e) for r in bases if r!=p for e in (1,2) if P<=r**e<=Q]
 assert len({r for r,e in opts})==len(opts)
 n_ab=n_prim=n_bad=0
 for mask in range(1<<len(opts)):
  fs=[(p,a)]+[v for i,v in enumerate(opts) if (mask>>i)&1]
  N=prod(r**e for r,e in fs);S=prod(sum(r**i for i in range(e+1)) for r,e in fs);E=S-2*N
  if E<=0:continue
  n_ab+=1
  if not all(S*sum(r**i for i in range(e)) < 2*(N//r)*sum(r**i for i in range(e+1)) for r,e in fs):continue
  n_prim+=1
  if all(E>S//sum(r**i for i in range(e+1))-N//r**e for r,e in fs):
   n_bad+=1;found.append(N)
 total_primitive+=n_prim
 print('P',P,'optional blocks',len(opts),'abundant',n_ab,'primitive',n_prim,'all deletion totals below E',n_bad)
assert sorted(found)==expected and total_primitive==115
witnesses={3465:[495,63],2107575:[123975,12325,855,95],2252925:[132525,3825,323,31,5,1],172136025:[7484175,930465,131905,13485,2325,155]}
for N,ds in witnesses.items():
 S=sum(i for i in range(1,isqrt(N)+1) if N%i==0 for i in ({i,N//i}));E=S-2*N
 assert len(ds)==len(set(ds)) and sum(ds)==E and all(N%d==0 and d<N for d in ds)
 print('semiperfect exception:',N,'excess',E,'omitted',ds)
print('All four exceptions and the exact finite menu verified.')

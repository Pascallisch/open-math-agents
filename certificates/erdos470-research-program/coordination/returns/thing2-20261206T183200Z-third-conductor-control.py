# Thing 2, 2026-12-06. Exact finite controls accompanying the signed conductor derivation.
from itertools import combinations
from math import prod
from sympy import divisors, factorint
primes=(3,5,7,11,13,17,19,23,29,31,37)
checks=0
for s in range(3,7):
 for fp in combinations(primes[:7],s):
  f=prod(fp)
  if f%8!=1 or f%35:continue
  for r in range(1,9):
   for ds in combinations(primes,r):
    n=prod(ds)
    actual=sum(d>1 and d%f!=0 for d in divisors(n))
    expected=2**r-1-(2**(r-s) if n%f==0 else 0)
    assert actual==expected
    if any(p not in fp for p in ds):
     assert actual>=2**r-1-(2**(r-s) if r>s else 0)
    checks+=1
for h in (315,1155):
 j=prod(p for p,a in factorint(h).items() if a%2)
 f=prod(p for p,a in factorint(3*j).items() if a%2)
 assert j%8==3 and f%8==1 and f%35==0 and len(factorint(f))>=3
 print(h,j,f)
print(checks,'fixed-conductor menu checks')

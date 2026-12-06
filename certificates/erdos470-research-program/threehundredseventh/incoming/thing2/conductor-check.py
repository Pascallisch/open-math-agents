from itertools import combinations
from math import prod,isqrt

P=(3,5,7,11,13,17,19,23,29,31,37)
N=0
for s in range(3,7):
 for C in combinations(P[:7],s):
  f=prod(C)
  if f%8!=1 or f%35:continue
  mask=prod(C)
  for r in range(1,9):
   for S in combinations(P,r):
    marked=[i for i,p in enumerate(S) if f%p==0]
    # Literal divisors constructed by repeated doubling of the list.
    val=[1]
    for p in S:val+=[p*x for x in val]
    exc=sum(x%f==0 for x in val)
    assert exc==(1<<(r-s)) if len(marked)==s else exc==0
    eligible=len(val)-1-exc
    if len(marked)<r:
     assert eligible>=2**r-1-(2**(r-s) if r>s else 0)
    N+=1
for H,J,f in [(315,35,105),(1155,1155,385)]:
 ds=sum(d for d in range(1,H+1) if H%d==0)
 assert ds==2*H-6 and H%8==J%8==3 and f%8==1 and f%35==0 and f!=35
 assert H%J==0 and isqrt(H//J)**2==H//J
 assert 3*J%f==0 and isqrt(3*J//f)**2==3*J//f
assert N==15840
print(N,'literal divisor menu controls and both actual small kernels')

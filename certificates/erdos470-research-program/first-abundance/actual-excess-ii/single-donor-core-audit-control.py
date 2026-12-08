#!/usr/bin/env python3
from math import gcd,isqrt

def divs(n):
 out=set()
 for d in range(1,isqrt(n)+1):
  if n%d==0:out|={d,n//d}
 return sorted(out)
H,B,r,g=35,33,257,3
assert gcd(H,B)==gcd(H*B,r)==1
assert all(r%d for d in range(2,isqrt(r)+1))
A=H*B; N=A*r; sh=sum(divs(H)); sb=sum(divs(B));S=sum(divs(A));D=2*A-S
E=sum(divs(N))-2*N; M=(sh-H)*sb
assert (A,S,D,E,M)==(1155,2304,6,762,624)
coins=[d*e for d in divs(H) if d<H for e in divs(B)]
assert len(set(coins))==len(coins) and sum(coins)==M
C={0}
for c in coins:C|={x+c for x in tuple(C)}
assert set(range(g,M-g+1))<=C
assert 2*r<=E<3*r and E>=r+g
assert H*E<=D*r*(sh-H)+sh*(r-g)
w=[r,231,165,55,33,21]
assert sum(w)==E and len(w)==len(set(w)) and all(N%d==0 and d<N for d in w)
assert all(2*(N//p)>sum(divs(N//p)) for p in (3,5,7,11,r))
print('PASS: bank center, actual aperture, single-r witness and strict deletions')

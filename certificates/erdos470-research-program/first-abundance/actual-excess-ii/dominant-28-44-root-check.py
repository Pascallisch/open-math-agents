#!/usr/bin/env python3
"""Two fixed g root menus and physical subset-sum checks."""
from itertools import combinations
from math import isqrt

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def H(p,g):return p*p+(1-g)*p+1
def U(p,g):return p*p-g*p+g
for g,want in [(14,{3,5,7,11,13,23}),(22,{19,23,37})]:
 E=2*g
 roots={ell:tuple(x for x in range(ell) if H(x,g)%ell==0) for ell in range(3,E+1,2) if prime(ell)}
 roots={ell:xs for ell,xs in roots.items() if xs}
 assert set(roots)==want
 print('g',g,'raw root primes and classes',roots)
 if g==14:
  assert all(U(x,g)%3 for x in range(3))
  for ell in (3,5,11):
   assert all(H(x,g)%(ell*ell)!=0 for x in range(ell*ell) if H(x,g)%ell==0)
  menu=[1,7,13,23]
 else:menu=[1,19,23,37]
 sums={sum(t) for k in range(len(menu)+1) for t in combinations(menu,k)}
 assert E not in sums
 print('candidate small-divisor menu',menu,'misses actual excess',E)

#!/usr/bin/env python3
from math import prod,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sigma(F):return prod(sum(p**j for j in range(e+1)) for p,e in F)
hF=((3,2),(5,1),(7,1));h=prod(p**e for p,e in hF)
assert h==315 and sigma(hF)==624<2*h
rows=[
 ((101,),31815,18,(3,15),(-1626,-2118,-1134,-6)),
 ((157,173),8555715,43578,(3297,6055,7065,27161),(-425346,-563118,-300114,-414,-318)),
 ((257,349,353),9973413135,82530,(35,11565,12355,15705,15885,26985),(-511431690,-664880454,-356183010,-300510,-163062,-159390)),
 ((353,389,409,577),10207842996015,8299170,(8655,12355,18405,8259755),(-523476574410,-680521483206,-364564783890,-163351710,-134549190,-121726350,-61200990)),
]
for k,(ps,N,E,cert,expected) in enumerate(rows,1):
 assert len(ps)==k and len(set(ps))==k and all(prime(p) and p%4==1 and h%p for p in ps)
 F=list(hF)+[(p,1) for p in ps]
 assert N==prod(p**e for p,e in F) and sigma(F)-2*N==E>0
 assert len(set(cert))==len(cert) and sum(cert)==E
 assert all(N%d==0 and d<N for d in cert)
 deletions=[]
 for p,e in F:
  reduced=[(r,e0-(r==p)) for r,e0 in F]
  value=sigma(reduced)-2*(N//p)
  assert value<0
  deletions.append(value)
 assert tuple(deletions)==expected
 print('K',k,'fresh',ps,'N',N,'E',E,'certificate',cert,'deletion excesses',tuple(deletions))

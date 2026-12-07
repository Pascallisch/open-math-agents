"""Exact residue table and physical r=151 donor countercontrol."""
from math import isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
for r in (1,5,7,11):
 good=[]
 for d in range(1,13,2):
  if sum(pow(r,j,12) for j in range(d))%12 in (1,11):good.append(d)
 print('input residue',r,'allowed odd d mod12',good)
r=151;a=6;ell1=1499;ell2=7960598843
assert all(prime(x) for x in (r,ell1,ell2))
assert r%12==7 and pow(21,(r-1)//2,r)==1
assert sum(r**j for j in range(a+1))==ell1*ell2
for ell in (ell1,ell2):
 assert pow(3,(ell-1)//2,ell)==1
 assert pow(ell,(r-1)//2,r)==r-1
 assert pow(r,(ell-1)//2,ell)==1
 assert pow(r,7,ell)==1 and r%ell!=1
assert (ell1*ell2)%r==1
print('sigma(151^6)=1499*7960598843; each output is a nonresidue mod151, product 1')

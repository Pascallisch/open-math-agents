"""Literal exact gcd closure of the two retained compatibility relaxations."""
from math import gcd,isqrt
for p,ell,n,expect in [(113,4079,2039,24469),(131,359,179,3581)]:
 A=(5**n-1)//4
 B=(p**n-1)//(p-1)
 while A%ell==0:A//=ell
 while B%ell==0:B//=ell
 g=gcd(A,B)
 assert g==expect and all(g%d for d in range(2,isqrt(g)+1))
 assert A>g and A%g==0 and A%(g*g)!=0
 print('second base',p,'small output',ell,'order',n,'gcd',g,'valuation exactly one; impossible')

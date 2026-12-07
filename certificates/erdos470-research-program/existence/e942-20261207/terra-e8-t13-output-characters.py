#!/usr/bin/env python3
from math import isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
for p,ell,other in ((23,79,7),(47,37,61),(53,409,7),(59,3541,1)):
 F=p*p+p+1
 assert prime(p) and prime(ell) and (other==1 or prime(other))
 assert F==ell*other and pow(-13%ell,(ell-1)//2,ell)==ell-1
 assert (p*p*p-1)%ell==0 and p%ell!=1 and pow(p,(ell-1)//2,ell)==1
 print('base, sigma(p²), inert factor:',p,F,ell,'Euler residue:',ell-1)

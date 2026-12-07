#!/usr/bin/env python3
from math import gcd,isqrt,prod
for ps,ell in [((5,7,13,17,41,43),3102731),((5,7,13,17,41,47),19237)]:
 H=prod(p*p for p in ps);S=prod(p*p+p+1 for p in ps);D=2*H-S
 assert gcd(H,S)==1 and 3*H%9==3 and S%3==0 and D%3==2
 assert D%ell==0 and ell%8 in (3,5) and all(ell%i for i in range(2,isqrt(ell)+1))
 assert (H-2)%D!=0
 print('bases',ps,'defect',D,'bad prime',ell,'bad prime mod8',ell%8,'remainder',(H-2)%D)
print('exact controls pass')

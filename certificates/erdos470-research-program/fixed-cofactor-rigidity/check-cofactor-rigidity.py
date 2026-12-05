#!/usr/bin/env python3
from math import isqrt

def sigma(n):
 return sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
H=15147;S=sigma(H);d=2*H-S;e=5346
assert H==3**4*11*17 and (S,d)==(26136,4158)
assert H%5 and H%7 and d%7==0 and d%49
assert all(sigma(H*t)-2*H*t==e for t in (5,49))
assert 7-5==1+e//d and e>d>=7 and d*(d+1)>2*H
print('H,S,d,e',H,S,d,e,'singleton',5,'repeated',7,2)

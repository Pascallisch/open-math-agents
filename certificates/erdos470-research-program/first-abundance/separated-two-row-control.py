#!/usr/bin/env python3
from math import isqrt

def divisors(n):
    a=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(a+[n//d for d in a]))
def sigma(n):return sum(divisors(n))
H,p,q=675,13,29
N=H*p*q;E=sigma(N)-2*N
assert (N,E,sigma(H),sigma(H)-H)==(254475,11850,1240,565)
defects={r:2*(N//r)-sigma(N//r) for r in (3,5,13,29)}
assert all(v>0 for v in defects.values())
coins=divisors(H)[:-1]; bits=1
for d in coins:bits|=bits<<d
assert all((bits>>v)&1 for v in range(23,543))
x=sum(coins)-3-5-15;y=135+25;z=135+25+3+1
assert (x,y,z)==(542,160,164)
assert p*x+q*y+z==E
assert 23*p<=565-46+1 and 23*q<=565-46+1+p*565
print('N,E,prime-direction defects:',N,E,defects)
print('E=13·542+29·160+164, layer p=13: t=542, residual=',E-13*542)

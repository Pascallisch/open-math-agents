#!/usr/bin/env python3
from math import isqrt

def divisors(n):
    a=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(a+[n//d for d in a]))
def sigma(n):return sum(divisors(n))
H,p,q=9675,11,13
N=H*p*q; E=sigma(N)-2*N;s=sigma(H)-H;g=37
assert (N,E,s)==(1383525,211926,8057)
assert 2*H-sigma(H)>0 and 2*H*p-sigma(H*p)>0
bits=1
for d in divisors(H)[:-1]:bits|=bits<<d
assert all((bits>>v)&1 for v in range(g,s-g+1))
W=s-2*g+1
assert p*g<=W and q*g<=W+p*s
proper_row_upper=(1+p+q)*s-g
assert E>proper_row_upper+H
assert E==p*H+11*4828+13*4000+393
assert all((bits>>z)&1 for z in (4828,4000,393))
print('N,E:',N,E,'H,center:',H,(g,s-g))
print('proper-row upper:',proper_row_upper,'plus H:',proper_row_upper+H)
print('E=pH+11·4828+13·4000+393; Hp deficiency:',2*H*p-sigma(H*p))
print('N/5 deficiency:',2*(N//5)-sigma(N//5),'(negative, so not primitive)')
H,p,q=825,13,17
N=H*p*q; E=sigma(N)-2*N;s=sigma(H)-H;g=23
assert (N,E,s)==(182325,10326,663)
assert all(2*(N//r)>sigma(N//r) for r in (3,5,11,13,17))
bits=1
for d in divisors(H)[:-1]:bits|=bits<<d
assert all((bits>>v)&1 for v in range(g,s-g+1))
assert p*g<=s-2*g+1 and q*g<=s-2*g+1+p*s
assert g<=E<=(1+p+q)*s-g and q<2*p
print('primitive close-prime control:',N,'E:',E)

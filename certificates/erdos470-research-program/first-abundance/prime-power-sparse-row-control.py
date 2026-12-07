#!/usr/bin/env python3
from math import isqrt,prod

def divs(n):
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(lo+[n//d for d in lo]))
def sig(n):return sum(divs(n))
H,p,q,a,b=80997,11,13,2,2
P,Q=p**a,q**b;N=H*P*Q;E=sig(N)-2*N
assert (N,E,sig(H)-H)==(1656307653,16959894,55803)
defects={r:2*(N//r)-sig(N//r) for r in (3,7,11,13,19,29)}
assert all(v>0 for v in defects.values()) and defects[q]==94962
D=divs(H)[:-1];s=sum(D);bits=1
for d in D:bits|=bits<<d
g=67; assert all(bits>>v&1 for v in range(g,s-g+1))
vals=[v for v in range(s+1) if bits>>v&1]
Delta=max(v-u for u,v in zip(vals,vals[1:]))
assert Delta==8 and max(p,q)*Delta<=s-2*g+1
certs={
51000:[3,19,21,29,49,57,87,147,203,551,609,931,1421,1653,2793,3857,11571,26999],
55736:[1,19,21,29,49,87,133,147,203,399,551,609,931,1421,1653,2793,3857,4263,11571,26999],
11778:[3,7,19,21,29,49,87,133,147,399,551,609,1421,1653,2793,3857],
}
for v,coins in certs.items():
    assert len(coins)==len(set(coins)) and all(c in D for c in coins) and sum(coins)==v
assert E==q*q*51000+H+p*H+(p+p*p)*55736+11778
assert E==p*749829+8711775
print('N,E,defects:',N,E,defects)
print('H center:',(g,s-g),'max gap:',Delta,'P,Q:',P,Q)
print('one q² row + proper A: E=',E,'p=11 overlap t=749829')

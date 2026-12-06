#!/usr/bin/env python3
from math import isqrt,prod

def ds(n):
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(lo+[n//d for d in lo]))
def sig(n):return sum(ds(n))
def gap(u,v,k):
    z=sorted({i*v%u for i in range(k+1)})
    return max([z[i+1]-z[i] for i in range(len(z)-1)]+[u+z[0]-z[-1]])

N=15015; H=15; p=13; E=sig(N)-2*N
assert E==2226 and 2*(N//p)-sig(N//p)==6
assert all(2*(N//q)>sig(N//q) for q in (3,5,7,11,13))
U=N//H
for v in ds(U):
    if v in (1,p):continue
    assert all(gap(p,v,k)>4 for k in range(4))
F=[33,55,91,143,455,1365]
assert sum(F)==2142 and len(set(F))==len(F)
rows={d*h for d in (1,7,13) for h in (1,3,5)}
assert not rows.intersection(F) and all(N%d==0 and d<N for d in F)
assert E==sum(F)+3+13*3+7*6
assert E==13*161+133 and gap(13,7,3)==6
assert sum([3,7,11,35,105])==161 and all((N//13)%d==0 for d in [3,7,11,35,105])
assert sum([3,7,33,35,55])==133 and all((N//13)%d==0 for d in [3,7,33,35,55])
assert (13+1)*3-7*3+1>0
print('15015: all secondary multipliers fail for anchor 13; actual E represented, t=161')

N=8925;E=sig(N)-2*N
assert E==6 and all(2*(N//q)>sig(N//q) for q in (3,5,7,17))
assert E==1+5 and E<7*23 and gap(7,17,1)==4
print('8925: central p-layer is outside actual excess; E=1+5')

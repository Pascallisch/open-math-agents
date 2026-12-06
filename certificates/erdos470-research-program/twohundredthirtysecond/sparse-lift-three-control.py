#!/usr/bin/env python3
from math import prod,isqrt

ps=[5,13,17,29,37,41,53]
Q=[966773,1045213,1185665,1313845,2166905,2331629,
   3696485,4096105,4833865,5226065,17768621]
assert all(p%4==1 and all(p%d for d in range(2,isqrt(p)+1)) for p in ps)
P=prod(ps); N=3*P; sig=4*prod(p+1 for p in ps); E=sig-2*N
assert (N,P,E)==(7729350135,2576450045,178524690)
assert len(set(Q))==len(Q) and all(P%q==0 and q not in (1,5,P) for q in Q)
assert E==1+5+4*sum(Q)
defects={p:2*(N//p)-(sig//(p+1)) for p in [3]+ps}
assert all(x>0 for x in defects.values())
terms=[1,5]+[v for q in Q for v in (q,3*q)]
assert len(set(terms))==len(terms) and all(N%d==0 and d<N for d in terms)
assert sum(terms)==E
p=53;t=sum(d//p for d in terms if d%p==0)
assert t<=E//p
print('N, E, defects:', N,E,defects)
print('Q:',Q,'paired representation uses',len(terms),'divisors; p=53 overlap t=',t)

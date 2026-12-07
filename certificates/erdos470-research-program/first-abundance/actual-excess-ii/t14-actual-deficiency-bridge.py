#!/usr/bin/env python3
"""Replay a single signed T14 input and a disjoint asymmetric row witness."""
from itertools import product
from math import prod
f={3:2,19:1,5:1,11:1,113:1}
N=prod(p**a for p,a in f.items());sig=prod(sum(p**j for j in range(a+1)) for p,a in f.items());E=sig-2*N
assert (N,E)==(1062765,8550)
for p,a in f.items():
 old=sum(p**j for j in range(a+1));new=sum(p**j for j in range(a))
 assert sig//old*new<2*(N//p)
core=[1,3,9,19,57,171];K=171;S=sum(core);D=2*K-S
assert (S,D)==(260,82)
V={0}
for d in core:V|={s+d for s in V}
V=sorted(V);assert max(y-x for x,y in zip(V,V[1:]))==D
coins=sorted(w*d for w,d in product((1,5,11),core));assert len(coins)==len(set(coins))==18
bits=1
for c in coins:bits|=bits<<c
assert (bits>>8)&((1<<(4412-8+1))-1)==(1<<(4412-8+1))-1
assert ((E-4412+54)//55,(E-8)//55)==(76,155)
assert 76 in V and E-55*76==4370
w=core+[5*d for d in core if d not in (1,9)]+[11*d for d in core]+[55*d for d in (19,57)]
assert len(w)==len(set(w))==18 and sum(w)==E
assert all(0<d<N and N%d==0 for d in w)
print('N',N,'actual E',E,'core true deficiency',D,'core gap',D)
print('unit+5+11 rows contain [8,4412]; 55-row local coefficient window [76,155]')
print('18 distinct proper divisors',*w)

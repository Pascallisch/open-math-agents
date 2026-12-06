"""Exact finite control: the actual excess is represented without the last prime."""
from itertools import combinations
from math import isqrt,prod


def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
P=[p for p in range(29,984,2) if prime(p)]
assert len(P)==157 and P[-1]==983
A=prod(P);sigA=prod(p+1 for p in P);D=2*A-sigA
assert D>0
q=(sigA-1)//D
while not prime(q):q-=1
assert q==7853 and q>P[-1]
N=A*q; E=sigA-D*q
assert E==sigA*(q+1)-2*N and E>0
# log(984)<7, so this exact integer comparison covers the prefix size threshold.
assert A>=8*7*7*E
assert all(sigA*(q+1)//(p+1)<2*(N//p) for p in P+[q])

base=P[:8];P0=prod(base)
proper=sorted(prod(S) for i in range(len(base)) for S in combinations(base,i))
s0=prod(p+1 for p in base)-P0;assert sum(proper)==s0
G=[d for d in proper if d<=1500]
bits=1
for d in G:bits|=bits<<d
g,U=3225,8095
assert (bits>>g)&((1<<(U-g+1))-1)==(1<<(U-g+1))-1
for d in proper[len(G):]:
    assert d<=U-g+1;U+=d
assert U>=s0-g
U=s0-g
for p in P[len(base):]:
    assert U-g>=p*g-1;U*=p+1
assert U==prod(p+1 for p in P[len(base):])*(s0-g)
assert g<=E<=U
print(f'Prefix A through prime {P[-1]}, final prime {q}, strict primitive abundance, {len(str(E))}-digit excess')
print('Exact prefix size threshold passed. The eight-prime proper center and 149 optional folds represent E without offering any q-scaled coins.')
print('Finite control for the descent mechanism, not an effective onset of the asymptotic density criterion.')

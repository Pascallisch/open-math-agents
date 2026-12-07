"""Recompute Thing 2's frozen 12-coin physical overlap, with all prime deletions."""
from math import prod
from sympy import divisors,divisor_sigma,isprime
K=(3*7*11*13)**2
h=819
q,u,P=65951,65957,66071
N=K*q*u*P
sig=lambda n:int(divisor_sigma(n))
E=sig(N)-2*N
front=(39,14157,39039,693693,1288287)
qdigits=(13,3549,16731,91091)
pairdigits=(273,24843,33033)
assert all(isprime(x) for x in (q,u,P))
assert sig(K)==18_035_199 and 2*K-sig(K)==h
assert tuple(sum(x)//h for x in (front,qdigits,pairdigits))==(2485,136,71)
assert tuple(sum(x) for x in (front,qdigits,pairdigits))==(2035215,111384,58149)
assert all(K%d==0 for row in (front,qdigits,pairdigits) for d in row)
W=front+tuple(q*d for d in qdigits)+tuple(u*P*d for d in pairdigits)
assert len(set(W))==12 and all(0<d<N and N%d==0 for d in W) and sum(W)==E==253411673744502
assert sig(K)*(1+q+u+P)<E
Nprimes=(3,7,11,13,q,u,P)
ds=[2*(N//w)-sig(N//w) for w in Nprimes]
assert min(ds)>0
print('N, E:',N,E)
print('immediate-deletion deficiencies:',ds)
print('physical coins:',W)
for z in (q,u,P):
    m=N//z
    A=tuple(d//z for d in W if d%z==0)
    B=tuple(d for d in W if d%z)
    t=sum(A); b=sum(B)
    assert t<=E//z and z*t+b==E
    assert all(0<a<m and m%a==0 for a in A)
    assert all(N//z%c==0 for c in B)
    print('prime, t, E-pt:',z,t,b)

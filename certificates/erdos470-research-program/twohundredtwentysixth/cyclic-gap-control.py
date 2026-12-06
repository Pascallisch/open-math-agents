#!/usr/bin/env python3
from math import isqrt

def divisors(n):
    a=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(a+[n//d for d in a]))

def sigma(n):
    return sum(divisors(n))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

N=13626795
primes=[3,5,7,13,67,149]
assert all(prime(p) for p in primes)
product=1
for p in primes: product*=p
assert product==N
E=sigma(N)-2*N
assert E==164010
proper=divisors(N)[:-1]
proper_set=set(proper)
assert all(E-d not in proper_set for d in proper if d<E-d)
defects={p:2*(N//p)-sigma(N//p) for p in primes}
assert all(d>0 for d in defects.values())
H=105; bits=1
for d in divisors(H)[:-1]: bits|=bits<<d
assert all(bits>>x&1 for x in range(18,70))
u,v,B,k=67,149,51,1
assert u>B+1 and v-u>B+1
res=sorted({j*v%u for j in range(k+1)})
gaps=[res[i+1]-res[i] for i in range(len(res)-1)]+[u+res[0]-res[-1]]
assert max(gaps)<=B+1
assert u*B+B-v*k+1>=v
F=15*u*v
G=E-F-18*(1+u+v)
assert v*k<=G<=(u+v+1)*B-v*k
assert F+u*59+v*69+31==E
assert all(bits>>x&1 for x in (59,69,31))
t=15*u+69
assert t<=E//v and E-v*t==u*59+31
print('N, E, prime-direction defects:',N,E,defects)
print('residues, gaps, target, window:',res,gaps,G,(v*k,(u+v+1)*B-v*k))
print('no proper-divisor pair; p=149 overlap t=',t)

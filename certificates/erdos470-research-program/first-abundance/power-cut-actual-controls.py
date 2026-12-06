#!/usr/bin/env python3
from math import isqrt
from itertools import combinations

def divisors(n):
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(lo+[n//d for d in lo]))
def sigma(n):return sum(divisors(n))
def sums(n,cap,proper=False):
    ds=divisors(n)
    if proper:ds=ds[:-1]
    S={0}
    for d in ds:
        S|={s+d for s in S if s+d<=cap}
    return S

N=8925; E=sigma(N)-2*N;p=5;a=2;h=N//(p**a);d=2*(N//p)-sigma(N//p)
assert E==6 and h==357 and d==114 and sigma(h)==576
assert E not in sums(h,E) and E-p in sums(h,E)
assert sigma(h)-E==570 and sigma(h)-E+p==575
assert 570 not in sums(h,576) and 575 in sums(h,576)
assert all(2*(N//q)>sigma(N//q) for q in (3,5,7,17))
print('8925: E=6, dual targets 570 absent, 575 present, p=5 overlap t=1')

N=351351;E=sigma(N)-2*N
assert E==18 and all(2*(N//p)>sigma(N//p) for p in (3,7,11,13))
coins=[d for d in divisors(N)[:-1] if d<=E]
answers=[c for k in range(len(coins)+1) for c in combinations(coins,k) if sum(c)==E]
assert coins==[1,3,7,9,11,13] and answers==[(7,11)]
for p,j,least in [(3,2,3),(7,1,3),(11,1,3),(13,1,3)]:
    assert E<p**j*least
for p,a in [(3,3),(7,1),(11,1),(13,2)]:
    m=N//p;h=N//p**a; L=E//p
    A=sums(m,L,True)
    B={t for t in range(L+1) if E-p*t in sums(h,E)}
    print('p,A,B,hits:',p,sorted(A),sorted(B),sorted(A&B))
print('351351: simultaneous core 3, marked coins 7,9,11,13; unique 7+11')

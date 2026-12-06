#!/usr/bin/env python3
from fractions import Fraction as F
from math import isqrt,prod,gcd

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def sat(p):
    return F(p,p-1)
def sigma(n):
    return sum(d+(n//d if n//d!=d else 0) for d in range(1,isqrt(n)+1) if n%d==0)

P=prod(sat(p) for p in (3,7,31,127))*F(1024,1023)
assert P==F(8128,4455)
pure_three=P/sat(3)
assert prime(7) and not prime(49)
assert F(10,9)*(F(7,72)-F(1,50))==F(139,1620)
caps=(
    (P,F(139,1620)),
    (P,F(22,21)*F(13,360)),
    (P,F(26,432)),
    (P/sat(7),F(14,108)),
    (pure_three,F(3,10))
)
assert all(0<=S<1 and base/(1-S)<2 for base,S in caps)
assert F(3,6)+F(2,6*4)*F(3,2)==F(5,8)<F(2,3)
N=7*11*3**2*5**2
assert N==17325 and sigma(N)-2*N==4038 and gcd(12,4,6)==2

B=100000
G=set()
v=2
while v*3<=B:
    x=v*3
    while x<=B:
        G.add(x)
        x*=3
    v*=2
charged=[x-1 for x in sorted(G) if prime(x-1)]
S=F(B,B-2)*(F(1,2)-sum((F(1,x) for x in G),F(0)))
assert 0<S<1 and len(G)==74 and len(charged)==26
U=pure_three*prod(sat(p) for p in charged)/(1-S)
assert 2<U<F(2013173,1000000)
forced=[p for p in sorted([7,31,127]+charged) if U/sat(p)<2]
assert forced==[5,7,11,17,23,31,47,53,71,107,127]
assert not prime(3455) and prime(6911)
assert 128*27==3456 and (127+1)%128==0 and (107+1)%27==0
small_binary=[2**a-1 for a in range(2,10) if prime(2**a-1) and 2**a-1!=3]
opt=sorted((set(small_binary)|set(charged))-set(forced))
assert opt[:3]==[191,383,431]
assert prod(sat(p) for p in forced+opt[:3])*sat(6911)<2
print(f"{len(caps)} strict rational support exclusions; m=2 abundance control N={N}")
print(f"{len(G)} shifted values, {len(charged)} primes, cap < 2.013173")
print(f"mandatory {forced}; M divisible by 3456, q>=6911, at least 15 receiver bases")

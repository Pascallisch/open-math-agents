"""Exact replay for the exponent-dependent deficiency bounds of the W=1395 seed."""
from math import gcd, isqrt, prod


def prime(p):
    return p > 1 and all(p % d for d in range(2,isqrt(p)+1))


mods = (3,5,31,32,13)
reject = {m:[] for m in mods}
for T in range(2,105,2):
    if gcd(T,3*5*7*31) != 1:
        continue
    for m in mods:
        if not any(gcd(p,m)==1 and
                   ((T*(p*p+p+1)-7*p) if m in (3,5,31) else T*p*p-7*(p-1))%m==0
                   for p in range(1,m)):
            reject[m].append(T)
            break
    else:
        assert T==104
        print('first T occurring in every local modulus:', T)
assert sum(map(len,reject.values()))==22
print('T rejected at first obstructing modulus:',reject)

singles = [p for p in range(43,158) if prime(p) and gcd(p+1,3*5*7*31)==1]
assert singles==[43,67,73,103,127,151,157]
u0=prod(singles[:6])
u1=47**2*prod(singles[:4]+[151])
assert (u0,u1)==(415416757303,7225634778601)
assert prod(singles[:5])**6%13==1
assert u1**6%13==12
assert min(prod(singles),47**4*prod(singles[:4]),47**2*u0,53**2*prod(singles[:5]))>u1

f=lambda d: d*d-97*d+10816-104*465*u1
d2=591127529
assert f(d2-2)<0<=f(d2) and d2%2==1
print('a=2:',d2,'signed endpoints',f(d2-2),f(d2))

def h(d):
    x=(d+7)//2
    p=(isqrt(4*x-3)-1)//2
    return d*p+(d+7)//1893-465*u0

d3=4210224079
assert h(d3-2)<0<=h(d3) and d3%2==1 and gcd(d3,465)==1
print('a>=3:',d3,'signed endpoints',h(d3-2),h(d3))

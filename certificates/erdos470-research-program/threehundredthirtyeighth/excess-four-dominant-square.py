"""Exact rank and weighted size bounds. No candidate count or artificial input cap."""
from math import isqrt,prod
from fractions import Fraction
from collections import Counter
from sys import set_int_max_str_digits
set_int_max_str_digits(0)

L=15001
def trial_prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def eratosthenes(lim):
    a=bytearray(b'\1')*lim;a[:2]=b'\0\0'
    for p in range(2,isqrt(lim-1)+1):
        if a[p]:a[p*p::p]=b'\0'*((lim-1-p*p)//p+1)
    return a
flags=eratosthenes(L)
assert all(flags[n]==trial_prime(n) for n in range(L))
R=[p for p in range(7,L,6) if flags[p]]
bad=[s for s in range(7,504,4) if flags[s]]
def I(k):return prod(Fraction(r,r-1) for r in R[:k])
def required(x):return 2-Fraction(2*(x-1),x*x-x+1)
assert prod(R[:8])>20000**2 and I(7)<required(13)
assert I(182)<Fraction(19999,10000)<required(20001)
assert I(183)>2
# Independently replay the same rank floor without using the split at p=20000.
for k in range(1,183):
    P=prod(R[:k])
    x=max(13,(1+isqrt(4*P-3))//2)
    while x*x-x+1<P:x+=1
    assert I(k)<required(x)
print('rank floor for M',183,'distinct bases; last smallest base',R[182])
def min_height(r,kind):
    for e in range(4,34,2):
        if (e+1)%3==0 or (r%4==1 and e%4):continue
        if kind==0:
            ok=not any((e+1)%s==0 if r%s==1 else pow(r,e+1,s)==1 for s in bad)
        else:
            ok=all(sum(pow(r,k,s) for k in range(e+1))%s for s in bad)
        if ok:return e
    return 34
weights=[]
for r in R:
    e=min_height(r,0)
    assert e==min_height(r,1)
    weights.append((r**e,r,e))
weights.sort()
ordinary=weights[:182]
assert ordinary[-1][0]<L**4
print('ordinary block cost floor:',ordinary[-1], 'selected heights',dict(sorted(Counter(e for _,_,e in ordinary).items())),
      'bad output primes',len(bad),'base scan endpoint',L)
Z=prod(w for w,_,_ in ordinary)
for exponent in (1,13):
    M0=13**exponent*Z
    p0=(1+isqrt(4*M0-3))//2
    while p0*p0-p0+1<M0:p0+=1
    assert (p0-1)**2-(p0-1)+1<M0<=p0*p0-p0+1
    N0=p0**2*(p0*p0-p0+1)
    print('marked exponent lower',exponent)
    for name,x in (('M',M0),('p',p0),('N',N0)):
        s=str(x)
        print(name,'digits',len(s),'first 24 digits',s[:24])
    assert N0>10**(len(str(N0))-1)

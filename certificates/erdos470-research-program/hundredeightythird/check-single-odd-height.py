"""Literal integer and rational replay of the marked-base and height claims."""
from math import isqrt
from fractions import Fraction as Q
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def L(a,p):
    s=pow(a%p,(p-1)//2,p)
    return s if s in (0,1) else -1
def possible(p):
    return (p%8==3 and p%3==2 and L(p,61)==-1 and
            L(p+1,5)*L(p+1,7)==1 and (p+1)%13!=0 and prime(p))
assert next(p for p in range(101,948) if possible(p))==947
assert next(p for p in range(101,2532) if possible(p) and p%280 in (11,51,131))==2531
assert 35136>99*354
print('first necessary-sign primes: general 947, even half-index 2531')
T,S,D=17745,35136,354
assert (947+1)*(D*947-S)>8*(S+D)*947
def direct(p,a):
    return Q(T*p**a*(4*S*(p+1))**8,(D*p-S)**8)
v=direct(947,1)
assert int(v)==25365302239731971562367540362
assert direct(2531,3)>245*10**33
assert direct(947,5)>204*10**38
def weighted(beta,es):
    x=13**beta;T,S,D=105*x,208*x-16,2*x+16
    k=sum(es)
    den=D**k
    for a in es:den*=a**a
    return Q(T*(k*S)**k,den)
assert weighted(4,(1,2,2,2,2))>644*10**28
assert weighted(4,(3,2,2,2,2))>1899*10**33
assert weighted(6,(1,2,2,2,2))>10**32
assert weighted(2,(1,4,2,2,2))>284*10**31
n=253*10**26
assert v>n and 2*n*n*(n-2)**3>204*10**140
print('unique odd H > 2.53e28; a>=3 H > 2.45e35; extra even repetition H > 2.84e33')

assert prime(30941) and (13**5-1)//12==30941
T4=105*13**4;S4=208*13**4-16;D4=2*T4-S4
assert 103*D4<S4<104*D4
assert next(p for p in range(107,132) if prime(p) and p%8==3
            and (p+1)%13 and L(p+1,5)*L(p+1,7)==1 and L(35*p,30941)==1)==131
print('beta=4 marked lower bound 131 checked independently')
from pathlib import Path
results=(Path(__file__).with_name('check-unique-odd-profile-32.out')).read_text().splitlines()
assert len(results)==2 and all(r.endswith('hits 0') for r in results)
mk=lambda line,key:int(line.split(key+' ')[-1].split()[0])
assert sum(mk(r,'prime_steps') for r in results)==61459448
assert sum(mk(r,'terminal') for r in results)==61220702
L=10**32
assert 2*L*L*(L-2)**3>199*10**158
print('1e32 result records: 61,459,448 prime steps, 61,220,702 terminal checks, zero hits')

"""Exact finite product certificate; no claim for omitted input primes."""
from math import isqrt, prod
from fractions import Fraction
bound=100000
sieve=bytearray(b'\x01')*(bound+2)
sieve[0:2]=b'\x00\x00'
for n in range(2,isqrt(bound+1)+1):
    if sieve[n]: sieve[n*n::n]=b'\x00'*(((bound+1)-n*n)//n+1)
ps=[i for i,ok in enumerate(sieve) if ok]

def chi(r):
    if r in (2,5):return 0
    return 1 if pow(-10,(r-1)//2,r)==1 else -1

def split_output(n):
    for r in ps:
        if r*r>n:break
        if n%r==0:
            if chi(r)!=1:return False
            while n%r==0:n//=r
    return n==1 or chi(n)==1

ok=[p for p in ps if 7<p<=bound and p%3==2 and p%7 not in (2,4) and split_output(p*p+p+1)]
assert len(ok)==881 and ok[:5]==[83,89,101,131,173]
num,den=prod(ok),prod(p-1 for p in ok)
assert num*1000<1136*den and num*36413<43218*den
print('floor 7 ceiling 100000, admissible prime bases:',len(ok))
print('first bases:',*ok[:10])
print('saturated product < 1136/1000 < 43218/36413; checked by integer cross-products')

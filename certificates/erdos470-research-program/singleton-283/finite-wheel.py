"""Rational upper bounds for the index at fixed singleton 283, for every total rank."""
from math import isqrt
from fractions import Fraction
from sympy.ntheory import sqrt_mod

def primes(n):
    prime=bytearray([1])*(n+1)
    prime[0:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if prime[p]:
            prime[p*p::p]=bytes((n-p*p)//p+1)
    return prime

limit=10_000_000
allowed=primes(limit)
for l,isprime in enumerate(allowed[:10000]):
    if not isprime or l%3!=1 or pow(283,(l-1)//2,l) not in (0,l-1):
        continue
    for z in sqrt_mod(-3,l,all_roots=True):
        x = (int(z)-1)*pow(2,-1,l)%l
        allowed[x::l]=bytes((limit-x)//l+1)
allowed[71]=0
scale=1<<80
def ceildiv(x,y):return (x+y-1)//y
def mul(a,b):return ceildiv(a*b,scale)
count=0
u=ceildiv(284*scale,283)
quadratic = {j*j%283 for j in range(1,283)}
residues = {r for r in range(1,1132,2) if ((r*r+r+1)%283 in quadratic) == (r%4==3) and (r*r+r+1)%283!=0}
for q in range(11,limit+1,6):
    if allowed[q] and q%1132 in residues:
        u=ceildiv(u*(q*q+q+1),q*q)
        count+=1
v=ceildiv(scale*(limit*limit+limit+1),limit*limit)
def index_bound(n):
    result=u
    factor=v
    while n:
        if n%2:result=mul(result,factor)
        factor=mul(factor,factor)
        n//=2
    return result
lo,hi=0,limit
assert u<2*scale<index_bound(hi)
while hi-lo>1:
    mid=(hi+lo)//2
    if index_bound(mid)<=2*scale:lo=mid
    else:hi=mid
print('eligible primes through',limit,':',count)
print('upper index of all small factors including 283:',str(Fraction(u,scale)),float(Fraction(u,scale)))
print('required number of squared bases strictly above',limit,':',hi)
print('previous count index upper numerators:',index_bound(lo),'/',scale,'<',2*scale,'/',scale)

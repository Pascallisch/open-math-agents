"""Integer and additive checks for the general fold and the explicit 3,7 consequence."""
from fractions import Fraction
from itertools import product
from math import prod, gcd

def proper_bag(factors):
    ds=[1]
    for p,e in factors:
        ds=[d*p**i for d in ds for i in range(e+1)]
    ds.remove(max(ds))
    total=sum(ds)
    bits=1
    for d in ds:
        bits|=bits<<d
    return bits,total

def missing(bits,n):
    return {x for x in range(n+1) if not bits>>x&1}

holes={2,5,6,14,15,18,23,26,42,45,54,126,135}
for a,b in product(range(4,7),range(2,5)):
    bits,s=proper_bag([(3,a),(7,b)])
    expected=holes|{s-j for j in holes}
    mask=sum(1<<i for i in expected)
    assert (bits^((1<<(s+1))-1))==mask
c=136
k=2928-2*c+1
assert Fraction(k,3969)>=Fraction(2,3)
for z in (Fraction(3,7),Fraction(7,27)):
    assert z<Fraction(2,3)
assert Fraction(2,3)+Fraction(3,7)>1
assert Fraction(2,3)+Fraction(7,27)>Fraction(7,9)
assert Fraction(2,3)+Fraction(7,27)+Fraction(7,9)>1
assert Fraction(2,3)+Fraction(7,27)+Fraction(7,9)+1>Fraction(7,3)
for p,e in [(5,1),(11,2),(883,1)]:
    assert 3*p<=k
    bits,s=proper_bag([(3,4),(7,2),(p,e)])
    absent=bits^((1<<(s+1))-1)
    assert absent & ~sum(1<<i for i in holes|{s-j for j in holes})==0
print('Nine exact 3,7 rectangles and three joins, including the largest passing prime at 3969 and a repeated exponent.')
a,b=41,8
h=3**a*7**b
s=((3**(a+1)-1)//2)*((7**(b+1)-1)//6)-h
g=gcd(h,s)
assert g==441
assert h>g*(g+271)
assert (s-271)//3==52564888457611266891346976
assert (g+5)//6==74
for j in range(1,200):
    a,b=6*7**j-1,3**(j+1)-1
    assert a>=2*(j+1)+1 and b>=2*(j+1)
    g=21**(j+1)
    # Modular geometric sums with exact denominators
    assert pow(7,b+1,6*3**(j+1))==1
    assert pow(3,a+1,2*7**(j+1))==1
print('First 199 congruence minima checked by modular exponentiation. First class requires 74 large primes.')
ps=(5,7,11,13,17,19)
ratio=prod(Fraction(p,p-1) for p in ps)
assert 2-Fraction(1,7)<ratio<2 and ratio==Fraction(323323,165888)
print('The six-prime support beginning at 5 passes the unrestricted sufficient criterion.')

"""Small exact controls on the sign correction and the exponent inequality."""
from itertools import product
from math import gcd, prod
from sympy import jacobi_symbol

counts = [0, 0, 0]
for a in range(5,2001,2):
    s=2*a-3
    if gcd(s,6)>1:
        continue
    for r, expected in ((1,-1),(2,1)):
        v=expected*pow(6,-1,s) % s
        assert (a-r+2*a*v)%s==0
        counts[0]+=1
    assert (jacobi_symbol(6,s)==-1) == (a%12 in (5,7))
    counts[1]+=1
    for u in range(1,46,2):
        if u*u==a:
            assert ((2*u)**2-6)%s==0 and gcd(2*u,s)==1
            counts[2]+=1
print('specialized signs, Jacobi classes, square normalizations',*counts)
A,P,Q=35,43,47
assert 67*(P+1)*(Q+1)-2*A*P*Q==A-1 and 6*P*Q % 67==66
print('formal low-gap arithmetic fixture',A,P,Q,'excess',A-1)
passed=0
for n in range(1,5):
    bases=(3,7,11,23)[:n]
    r=prod(bases[:-1])
    for heights in product(range(1,9),repeat=n):
        y=prod(p**e for p,e in zip(bases,heights))
        for theta in (2,3,4,5,6):
            if sum(max(0,theta-e) for e in heights)<=theta:
                assert r**theta<=y
                passed+=1
print('exponent deficit bounds',passed)

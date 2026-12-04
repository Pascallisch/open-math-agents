"""Direct finite-ring and rational checks of the denominator conditions."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

blocks={
    4: [F(-5),F(-8,5),F(-3,8),F(-1,3)],
    5: [F(-3,2),F(-4,3),F(1,2),F(1),F(1)],
    6: [F(1),F(-2),F(-1,2)]*2,
    7: [F(2),F(-2),F(-3,4),F(1,3),F(1),F(-2),F(-1,2)]
}
def supported(z):
    n=abs(z.numerator*z.denominator)
    assert n
    for p in (2,3,5):
        while n%p==0:
            n//=p
    return n==1

for k,row in blocks.items():
    assert len(row)==k and prod(row)==prod(1+x for x in row)==1
    assert all(supported(y) for x in row for y in (x,1+x))
assert all((z.numerator*z.denominator)%3 for x in blocks[6] for z in (x,1+x))
for k, row in [(5,[1,1,1,2,3]),(6,[1,1,2,2,3,3]),(7,[1,2,2,2,3,3,3]),(8,[1,1,1,1,2,2,2,2])]:
    assert len(row)==k and prod(row)%5==prod(x+1 for x in row)%5==1 and len(set(row))>1
assert [r for r in product((1,2,3),repeat=4) if prod(r)%5==prod(x+1 for x in r)%5==1]==[(x,)*4 for x in (1,2,3)]
for a in (1,2,3):
    assert ((1-a**4)*(a+1)**3-(1-(a+1)**4)*a**3)%25 != 0
def permitted(k,m):
    if k==3:
        return gcd(m,30)==1 and m%49!=0
    return m%2 and (m%3 or k%2==0) and (m%9 or k%6==0) and (k!=4 or m%25!=0)
moduli = list(range(2,60))+[63,65,75,77,81,91,99,105,121,125,169]
for m in moduli:
    choices=[(x,x+1) for x in range(1,m) if gcd(x*(x+1),m)==1]
    reachable={(1,1)}
    for k in range(1,13):
        reachable={(a*u%m,b*v%m) for a,b in reachable for u,v in choices}
        if k>=3:assert ((1,1) in reachable)==bool(permitted(k,m)),(m,k)
print('Rational blocks at 4, 5, 6, 7 and four 5-adic smooth rows verified.')
print('Direct finite-ring reachability agrees at',len(moduli),'moduli and all lengths from 3 to 12.')

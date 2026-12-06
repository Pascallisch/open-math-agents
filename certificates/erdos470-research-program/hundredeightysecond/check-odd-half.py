"""Independent Jacobi arithmetic and residue tables for odd half-index divisors."""
from math import gcd
from itertools import product
def jac(a,n):
    assert n>0 and n%2
    a%=n
    j=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):j=-j
        if a%4==n%4==3:j=-j
        a,n=n%a,a
    return j if n==1 else 0
tab={}
for r,s in product(range(1,5),range(1,7)):
    v=tuple(h for h in (1,5,7,11) if jac(pow(r,h,5)+1,5)*jac(pow(s,h,7)+1,7)==1)
    if 1 in v:
        tab[r,s]=v
        assert {(u*w)%12 for u,w in product(v,repeat=2)}==set(v)
assert tab=={(1,2):(1,5,7,11),(1,4):(1,5,7,11),(1,5):(1,7),
             (2,2):(1,5),(2,4):(1,5),(2,5):(1,11),(3,1):(1,5),(3,3):(1,11)}
assert [p for p in range(280) if p%8==3 and p%5==1 and p%7 in (2,4,5)]==[11,51,131]
def s(p,h):return jac(pow(p,h,5)+1,5)*jac(pow(p,h,7)+1,7)
assert {(i,j) for i,j in tab if any(s(p,3)==1 for p in range(1,35) if (p%5,p%7)==(i,j))}=={(2,2),(2,4)}
for p in range(1,35):
    if (p%5,p%7) in ((2,2),(2,4)):
        assert [h for h in range(1,13,2) if s(p,h)==1]==[1,3,5]
tests=0
for p in range(11,840,8):
    if gcd(p,105)!=1:
        continue
    for h in range(1,54,2):
        z=p**h+1
        assert z%8==4
        n=z//4
        while n%3==0:n//=3
        if gcd(n,35)!=1:
            continue
        assert jac(35,n)*jac(p,n)==s(p,h)
        tests+=1
print('odd-h Jacobi controls',tests)
print('character table',tab)
print('half-index 3-part case: p5=2, p7 in {2,4}, v3(m)=1, all other factors 1 mod4')

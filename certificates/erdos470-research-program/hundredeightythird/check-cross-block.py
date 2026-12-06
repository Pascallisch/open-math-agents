"""Integer residue and reciprocity controls, not claimed solutions of the core equation."""
from itertools import product
from math import gcd,isqrt,lcm
def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def jac(a,n):
    assert n>0 and n%2
    a%=n;s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):s=-s
        if a%4==n%4==3:s=-s
        a,n=n%a,a
    return s if n==1 else 0
def order(a,n):
    z=a%n;k=1
    while z!=1:z=z*a%n;k+=1
    return k
for d in range(1,300,2):
    L=(13**d-1)//12
    assert L%7==1 and jac(L,5)==(-1)**((d-1)//2)
    x=L;t=d
    while t%3==0:
        assert x%3==0
        x//=3;t//=3
    assert x%3
for p in range(11,1000,8):
    if p==13 or not prime(p):continue
    assert (pow(13,p,p)-1)*pow(12,-1,p)%p==1
    assert p%order(13,p)==1%order(13,p) and p%4==3
assert (13**3-1)//12==183 and jac(35*13,61)==-1
cnt=0
# Synthetic exact congruence controls for L|6(35KV²−1); p-support need not itself satisfy sigma.
for K in (11,19,43,59,67,83,11*17,11*19*43,11*13*17):
    if K%8!=3 or gcd(K,105)!=1:continue
    for v in range(1,100):
        n=35*K*v*v-1
        n//=n&(-n)
        b=0
        while n%3==0:
            n//=3;b+=1
        assert jac(n,35*K)==1
        assert jac(n*3**b,35*K)==jac(3,K)**b
        cnt+=1
P=[p for p in range(101,524) if prime(p)]
r=[p for p in P if p%8==3 and p%3==2 and jac(p,61)==-1 and gcd(p,105*13)==1]
r2=[p for p in r if p%280 in (11,51,131)]
r3=[p for p in r if p%5==2 and p%7 in (2,4)]
print('output relation formal checks',cnt)
print('marked p≤523 at seed exponent β=2, no assumption on parity of half-index:',r)
print('add even half-index:',r2)
print('add 3 divides half-index:',r3)

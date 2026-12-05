"""Independent modular replay of the explicit square-seed classes."""
from math import gcd,isqrt
def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))
def factors(n):
    out=set()
    d=2
    while d*d<=n:
        while n%d==0:
            out.add(d)
            n//=d
        d+=1
    if n>1:
        out.add(n)
    return out
def order(a,p):
    n=p-1
    for q in factors(n):
        while n%q==0 and pow(a,n//q,p)==1:
            n//=q
    return n
L=(19399379,38798759)
a=5833206235887060
for i,p in enumerate(L):
    assert prime(p) and p%8==(3,7)[i] and gcd(order(3,p),60)==1
    assert (a+1)%order(3,p)==0 and a%60==0
    vals=range(1,16,2) if i==0 else range(1,23,2)
    for d in vals:
        assert pow((2 if i==0 else -2)*d%p,(p-1)//2,p)==p-1
    print('character prime',p,'donor order',order(3,p))
p=603901
assert prime(p) and order(3,p)==61
H=15**60
S=sum(3**j for j in range(61))*sum(5**j for j in range(61))
assert S%15==1 and S%p==0 and H<S<2*H
for d in [*range(1,16,2),-7,-11]:
    assert pow((2*d)%p,(p-1)//2,p)==p-1
assert pow(34,(p-1)//2,p)==1
assert 17*(H-17-45)>16*H
print('nine primes above',S-H-45,'for the specified square completion')

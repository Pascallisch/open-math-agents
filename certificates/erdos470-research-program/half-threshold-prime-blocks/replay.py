"""Exhaust all close fractions in complete small denominator windows; verify the inverse control."""
from math import gcd,isqrt,prod

def divisors(n):
    ds=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return sorted(set(ds+[n//d for d in ds]))

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

blocks=fractions=old=new=0
for p in filter(prime, range(3,61,2)):
    for a in range(1,9):
        S=sum(p**i for i in range(a+1))
        if S>150000:continue
        blocks+=1
        for v in range(3,S//gcd(2,S),2):
            if v%p==0:continue
            # The largest fraction strictly below alpha with denominator v.
            u=(2*p**a*v-1)//S
            if u<=v or gcd(u,v)>1:continue
            fractions+=1
            if (2*p**a*v-u*S)*v>=S:continue
            if (u,v)==(p-2,(p-1)//2):
                old+=1
            else:
                assert (u,v)==(p**a+p-1,(S+p)//2) and p%4==1 and a%4==0
                assert 2*p**a*v-S*u==1
                new+=1
print('complete prime-power denominator windows',blocks,'fractions tested',fractions,
      'first form',old,'second form',new)
y=3003**2
sigma=sum(divisors(y))
g=2*y-sigma
v=y//g
s=2*v-1
pairs=[]
for d in divisors((s+2)*(s-1)):
    e=(s+2)*(s-1)//d
    if d>=e:break
    p,q=s+d,s+e
    if prime(p) and prime(q) and gcd(y,p*q)==1:
        n=y*p*q
        assert sigma*(p+1)*(q+1)-2*n==2*g
        assert all(n%d==0 and d<n for d in (637,1001)) and 637+1001==2*g
        assert q*(p+1)<2*p*v**2
        pairs.append((p,q,n))
assert len(pairs)==1
print('all fresh pairs for',y,'at excess',2*g,pairs)

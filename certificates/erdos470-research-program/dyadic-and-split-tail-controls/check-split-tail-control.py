"""Exact split-output certificate and simultaneous local lifting transcript."""
from math import gcd, isqrt, prod
X=40005
A=13335
B=13312
E=2*X*23
assert 2*X==6*A and prod(sum(p**j for j in range(e+1)) for p,e in ((3,2),(5,1),(7,1),(127,1)))==6*B

def trial(n):
    return n==2 or n>2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2))

def lucas(n, g, factors):
    assert prod(p**a for p,a in factors)==n-1
    assert all(trial(p) for p,a in factors)
    assert pow(g,n-1,n)==1
    assert all(gcd(pow(g,(n-1)//p,n)-1,n)==1 for p,a in factors)

r,s,t=1974361,1855171,1847221
x,y,z=1461606049,2369005216117379957623141,1137409090021
assert all(trial(p) and p>E and p%23 not in (0,1) for p in (r,s,t))
lucas(x,11,((2,5),(3,2),(7,1),(41,1),(17683,1)))
lucas(y,7,((2,2),(3,3),(5,1),(6871,1),(113489,1),(221747,1),(25371187,1)))
lucas(z,2,((2,2),(3,2),(5,1),(7,1),(17,1),(109,1),(269,1),(1811,1)))
sig=lambda p,e:sum(p**j for j in range(e+1))
assert (sig(r,2),sig(s,4),sig(t,2))==(3*7*127*x,5*y,3*z)
assert all(pow(q,11,23)==1 for q in (x,y,z))
assert not ({r,s,t} & {x,y,z})
D=r*r*s**4
S=sig(r,2)*sig(s,4)
assert B*S<A*D and (B*S-A*D)%23==0 and S%9!=0
U0=D*t*t
S0=S*sig(t,2)
assert S0==3*A*x*y*z and B*S0<A*U0 and U0%9==1
K=B*S0//A
F=lambda p:K*sig(p,22)-U0*p**22-23
dF=lambda p:K*sum(j*p**(j-1) for j in range(1,23))-22*U0*p**21
assert F(-1)%8==0 and dF(-1)%4==2

def lift(p,a,h):
    if p==2:
        # Lift G(b)=F(-1+4b)/8 mod 2^(h-3), with G'(b) odd.
        b=0
        mod=1
        for _ in range(max(0,h-3)):
            b=next(b+j*mod for j in range(2) if F(-1+4*(b+j*mod))%(16*mod)==0)
            mod*=2
        return (-1+4*b)%(p**h)
    assert F(a)%p==0 and dF(a)%p!=0
    mod=p
    for _ in range(h-1):
        # Unique digit uses the inverse derivative modulo p.
        a+=((-F(a)//mod)*pow(dF(a),-1,p)%p)*mod
        mod*=p
    return a

def crt(classes):
    a,m=0,1
    for b,p in classes:
        a+=((b-a)*pow(m,-1,p)%p)*m
        m*=p
    return a,m

print('Certified distinct supplier inputs:',(r,s,t))
print('Certified new split output primes:',(x,y,z))
print('Two-supplier topology fails: exact ν3 σ(U)>=2, provided 1.')
print('Extended seed deficient; old valuations:',[(p,2 if p==3 else 1) for p in (3,5,7,127)])
classes=[]
for p,a in ((2,-1),(3,2),(5,4),(7,6),(13,4),(23,2),(127,14)):
    h=8
    z=lift(p,a,h)
    assert gcd(p,z)==1 and F(z)%p**h==0
    print('p, seed, derivative, lifted root mod p^8:',p,a,dF(a)%p,z)
    classes.append((z,p**h))
z,m=crt(classes)
assert gcd(z,m)==1 and z%23==2 and F(z)%m==0
print('CRT class mod (2·3·5·7·13·23·127)^8:',z)

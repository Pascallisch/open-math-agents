"""Unit-square criterion for a fixed deficient seed, and two-prime test constructions."""
from math import gcd,lcm,prod
from sympy import divisor_sigma,factorint,isprime,sqrt_mod
from sympy.ntheory.modular import crt

def unit_square(z,m):
    if gcd(z,m)!=1:return False
    for l,a in factorint(m).items():
        if l==2:
            if z%min(2**a,8)!=1:return False
        elif pow(z%l,(l-1)//2,l)!=1:
            return False
    return True

def test(b,t):
    s=int(divisor_sigma(b));d=gcd(b,s)
    if (s-t)%(2*d):return False
    m=s//d
    z=(s-t)//(2*d)*pow(b//d,-1,m)%m
    return unit_square(z,m)

def first(r,m,floor):
    n=floor+1+(r-floor-1)%m
    while not isprime(n):n+=m
    return n

def two_primes(b,t,M):
    assert test(b,t)
    s=int(divisor_sigma(b));d=gcd(b,s);m=s//d
    assert b%2 and s<2*b
    L=lcm(M,b,2*s)
    u0=(s-t)//(2*d)*pow(b//d,-1,m)%m
    residues=[];powers=[]
    for l,a in factorint(L).items():
        pp=l**a; power=gcd(m,pp)
        r=int(sqrt_mod(u0,power)) if power>1 else -1
        if (r*r+r+1)%l==0:r=-r
        assert gcd(r*(r*r+r+1),l)==1
        residues.append(r);powers.append(pp)
    qr=int(crt(powers,residues)[0])
    q=first(qr,L,max(abs(t),s,L,2*s//(2*b-s)+5))
    h=(q*q+q+1)
    assert (2*b*q*q+t-s)%(2*s)==0 and gcd(h,L)==1
    odd=((2*b*q*q+t)//s*pow(h,-1,L))%L
    assert odd%2
    e=odd-1+L
    vr,vm=map(int,crt([L,q],[1,-1]))
    v=first(vr,vm,max(s*h,5))
    assert s*h*v<2*b*q*q*(v-1)
    assert (s*h*(e+1)-2*b*q*q-t)%L==0
    assert gcd(b,s*h*(e+1))==gcd(b,t)
    assert pow(v,e,q)==1 and v%q==q-1
    print('seed',b,'target',t,'test modulus',M,'fresh q, r, even exponent',q,v,e)

if __name__=='__main__':
    tested=0
    for b in range(1,400,2):
        s=int(divisor_sigma(b))
        if s>=2*b:continue
        units=[u for u in range(1,2*s) if gcd(u,2*s)==1]
        residues={(s-2*b*u*u)%(2*s) for u in units}
        for t in range(-8,61):
            assert test(b,t)==(t%(2*s) in residues)
            tested+=1
    print('direct comparisons',tested)
    for b,t in [(19,6),(43,6),(283,6),(7,42),(1,1),(9,6)]:
        print('criterion',b,t,test(b,t))
        if test(b,t): two_primes(b,t,2**11*3*5*11)

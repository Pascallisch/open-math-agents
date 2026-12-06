"""Separate direct q search, at E=6 with both odd powered heights >=3."""
from math import isqrt
from sympy import primerange,factorint
from functools import lru_cache

@lru_cache
def primes(a,b):return tuple(map(int,primerange(a,b+1)))
def sigma_square(m):
    s=1
    for p,e in factorint(m).items():s*=(p**(2*e+1)-1)//(p-1)
    return s
def prime_power(x,base):
    a=0
    while x%base==0:
        x//=base;a+=1
    return x==1 and a>=3 and a%2
def endpoints(m,p,q,s,B):
    R=(p-1)*(q-1)*(2*m*m*s+6*B)
    for l,r in ((p,q),(q,p)):
        V=l**3
        while B*V-s*r<=isqrt(R):
            f=B*V-s*r
            if f>0 and R%f==0:
                T,rem=divmod(R//f+s*l,B)
                if not rem and prime_power(T,r):raise AssertionError((m,l,r,V,T))
            V*=l*l
cores=ps=qs=0
for m in range(1,5001,2):
    s=sigma_square(m);d=2*m*m-s
    if d<=0:continue
    cores+=1
    for p in primes(3,(4*m*m-1)//d):
        if s*p*p<=2*m*m*(p-1)**2:break
        if not m%p:continue
        ps+=1
        A=d*p-2*m*m; C=2*m*m*(p-1)
        assert A
        if A<0:
            P=p**3
            while P<= (s-1)//(-A):
                M=m*m*P; S=s*(p*P-1)//(p-1); D=2*M-S
                assert D>0
                z=min(isqrt(D+5),(2*M-1)//D)
                for q in primes(p+2,z):
                    if not m%q:continue
                    qs+=1
                    j=2*M-D*q
                    if (D+6)%j:continue
                    num=(q-1)*((D+6)//j)+1
                    if prime_power(num,q):raise AssertionError((m,p,q,P,num))
                P*=p*p
        else:
            hi=(C-1)//A
            if hi<p+2:continue
            def cr(n):
                x=isqrt(n)
                return x+(x*x<n)
            X=max(cr(2*A),cr((2*(s+6*(p-1))+p-2)//(p-1)))
            w=(16*A*s+C*(p-1)-1)//(C*(p-1))
            lo_end=min(hi,max(w,X)-1)
            right=max(p+2,lo_end+1,hi-w+1)
            # Deliberately scan both safe q bands, without unique-q inversion.
            for q in (*primes(p+2,lo_end),*primes(right,hi)):
                if not m%q:continue
                qs+=1
                endpoints(m,p,q,s,C-A*q)
print(cores,"deficient cores;",ps,"smaller prime tests;",qs,"direct larger prime tests; no candidate")

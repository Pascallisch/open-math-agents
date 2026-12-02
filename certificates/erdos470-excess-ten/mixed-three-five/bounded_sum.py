"""Separate bounded replay choosing primes directly and projecting the last pair sum."""
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt,prod
import sys

L=2_000_000
sieve=bytearray(b'\1')*(L+1)
for i in range(2,isqrt(L)+1):
    if sieve[i]:sieve[i*i::i]=bytes((L-i*i)//i+1)
primes=[i for i in range(13,L,6) if sieve[i]]
def prime(n):return n>=2 and all(n%j for j in range(2,isqrt(n)+1))

def nextpr(lo):
    i=bisect_left(primes,lo)
    while i<len(primes):yield primes[i];i+=1
    q=max(lo,L);q+=(1-q)%6
    while True:
        if prime(q):yield q
        q+=6

def terminal(U,V,lo,cap,c):
    # U=(5X-1)s, V=6Xh-U. p+q is 2 mod 6 and U*(p+q+1)=V*pq+10.
    low=max(lo,1+U//V);low+=(1-low)%6
    top=min(isqrt(cap),(U+isqrt(U*(U+V)-10*V))//V)
    if low>top:return
    g=gcd(U,V)
    if 10%g:return
    mod=V//g
    u0=(10//g*pow(U//g,-1,mod)-1)%mod
    step=mod
    while u0%6!=2:
        u0+=mod
        if u0>=7*mod:return
    step=6*mod//gcd(6,mod)
    bot=max(2*low+6,(4*U)//V-1)
    first=bot+(u0-bot)%step
    while low<=top:
        q=(U*(low+1)-10)//(V*low-U)
        umax=min(low+q,(V*cap+10)//U-1)
        if first>umax:return
        if (umax-first)//step<=32:
            for u in range(first,umax+1,step):
                c['sum discriminants']+=1
                r,rem=divmod(U*(u+1)-10,V);assert not rem
                disc=u*u-4*r
                if disc<0:continue
                z=isqrt(disc);p=(u-z)//2;q=(u+z)//2
                if z*z==disc and (u-z)%2==0 and low<=p<q and p%6==q%6==1 and prime(p) and prime(q):
                    yield p,q
            return
        c['direct first factors']+=1
        if q>low and q%6==1 and low*q<=cap and U*(low+q+1)-10==V*low*q and prime(low) and prime(q):
            yield low,q
        low+=6

def descend(ps,m,s,x,left,cap,c):
    b=6*x*m;a=(5*x-1)*s;d=b-a
    if d<=0 or 10%gcd(a,b):return
    low=max(ps[-1]+1 if ps else 13,1+a//d)
    if low**left>cap:return
    if left==2:
        c['terminal nodes']+=1
        for p,q in terminal(a,d,low,cap,c):
            sig=(5*x-1)*prod(j+1 for j in (*ps,p,q));n=3*x*prod((*ps,p,q))
            assert sig==2*n+10
            c['answers']+=1;print('WITNESS',n,ps,p,q,x,flush=True)
        return
    c['inner nodes']+=1
    for p in nextpr(low):
        if p**left>cap or a*(p+1)**left<=b*p**left:break
        u=m*p;v=s*(p+1)
        if v%25==0 or gcd(u,v)!=1:continue
        descend(ps+(p,),u,v,x,left-1,cap//p,c)

def run(cap):
    for k in range(2,len(primes),2):
        minm=prod(primes[:k])
        if 75*minm>cap:break
        counters=Counter();x=25
        while 3*x*minm<=cap:
            descend((),1,1,x,k,cap//(3*x),counters);x*=25
        assert counters['answers']==0
        print('COUNT',cap,k,dict(counters),flush=True)
    print('FINAL',cap,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run(10**int(sys.argv[1]))

"""Independent all-k magnitude bound using the product of (p+1)/2, allowing either exceptional residue."""
from array import array
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt,prod
from flint import fmpz
import sys

def odd_primes(top):
    table=bytearray([1])*((top+1)//2);table[0]=0
    for i in range(1,(isqrt(top)+1)//2):
        if table[i]:
            p=2*i+1;j=p*p//2;table[j::p]=bytes((len(table)-1-j)//p+1)
    return array('I',(2*i+1 for i in range(3,len(table)) if table[i]))

def shifted_factors(t,v,left,last):
    fs=fmpz(v).factor()
    assert prod(int(p)**e for p,e in fs)==v and all(p.is_prime() for p,e in fs)
    ds=[1]
    for p,e in fs:ds=[x*int(p)**j for x in ds for j in range(e+1)]
    ds.sort()
    def walk(T,V,r,lo):
        if r==1:
            if 2*V==T+1 and T>lo and fmpz(T).is_prime():yield (T,)
            return
        for j in range(bisect_left(ds,(lo+1)//2+1),len(ds)):
            x=ds[j];p=2*x-1
            if p**r>=T:break
            if V%x or T%p or not fmpz(p).is_prime():continue
            for more in walk(T//p,V//x,r-1,p):yield (p,)+more
    yield from walk(t,v,left,last)

class Audit:
    def __init__(self,ps,L):
        self.ps=ps;self.L=L;self.c=Counter()
    def check(self,n,s,q,r,history):
        self.c['nodes',r]+=1
        D=2*n-s
        if D<=0 or 6%gcd(2*n,2**r*s):return
        if r==1:
            p,rem=divmod(s-6,D)
            if not rem and p>q and n*p<=self.L and fmpz(p).is_prime():yield history+(p,)
            return
        H=max(q+1,s//D+1)
        if n*H**r>self.L:return
        i=bisect_left(self.ps,H);mins=[]
        for j in range(i,len(self.ps)):
            p=self.ps[j]
            if 6%gcd(2*n*p,(2**(r-1))*s*(p+1))==0:mins.append(p)
            if len(mins)==r:break
        if len(mins)<r:
            h=H+1-H%2;mins=list(range(h,h+2*r,2))
        tmin=prod(mins)
        if n*tmin>self.L or s*prod(p+1 for p in mins)<=2*n*tmin:return
        tmin=max(tmin,(s*r)**r//D**r+1)
        Q=prod(mins[:-1]);R=prod(p+1 for p in mins[:-1]);dt=2*n*Q-s*R
        room=self.L//n
        if dt>0:room=min(room,Q*(s*R-6)//dt)
        if room<tmin:return
        # If s is not divisible by 3, the remaining tuple must contain
        # the unique prime that is 2 modulo 3, and its product is 5 mod 6.
        c=1 if s%3==0 else 5
        A=s*2**r;B=2*n*c+6;M=12*n
        g=gcd(A,M)
        if B%g:return
        mod=M//g
        residue=(B//g)*pow(A//g,-1,mod)%mod
        lower=max(prod((p+1)//2 for p in mins),(2*n*tmin+6+A-1)//A)
        upper=(2*n*room+6)//A
        v=lower+(residue-lower)%mod
        if r==2 or v+24*mod>upper:
            self.c['shifted leaves',r]+=1
            for V in range(v,upper+1,mod):
                T,rem=divmod(A*V-6,2*n)
                assert rem==0 and T%6==c
                self.c['shifted products',r]+=1
                for suffix in shifted_factors(T,V,r,q):
                    assert s*prod(p+1 for p in suffix)==2*n*prod(suffix)+6
                    yield history+suffix
            return
        for j in range(i,len(self.ps)):
            p=self.ps[j]
            if n*p**r>self.L or s*(p+1)**r<=2*n*p**r:return
            if 6%gcd(2*n*p,2**(r-1)*s*(p+1))==0:
                yield from self.check(n*p,s*(p+1),p,r-1,history+(p,))
        raise ArithmeticError(('prime bank exceeded',history,r,H))

def controls(ps):
    for seq in ((13,19),(11,19),(7,19,31),(11,19,31),(7,19,31,43),(7,11,19,31,43)):
        T=prod(seq);F=prod(p+1 for p in seq)
        g=gcd(F,18*T)
        if 6%g:continue
        step=18*T//g
        s=(6//g)*pow(F//g,-1,step)%step+4*step
        n=(s*F-6)//(2*T)
        assert n%9==0 and s*F==2*n*T+6
        for L,want in ((n*T,True),(n*T-1,False)):
            a=Audit(ps,L)
            assert (seq in list(a.check(n,s,5,len(seq),())))==want,(seq,n,s,want)

def main():
    ps=odd_primes(4000000);controls(ps)
    e=int(sys.argv[1]);base=int(sys.argv[2]);upper=int(sys.argv[3]) if len(sys.argv)>3 else 1000
    L=10**e
    m=1
    for k,p in enumerate(ps,1):
        m*=p
        if 9*m>L:break
        if k<base:continue
        if k>upper:break
        job=Audit(ps,L);X=9;a=2
        while X*m<=L:
            for hit in job.check(X,(3*X-1)//2,5,k,()):
                raise ArithmeticError(('odd weird witness',X*prod(hit),a,hit))
            X*=3;a+=1
        print('limit',L,'k',k,'exponents through',a-1,'counts',dict(job.c),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

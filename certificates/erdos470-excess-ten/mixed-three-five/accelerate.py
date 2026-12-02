"""Alternative terminal search by a sharper product class and a balanced hyperbola split."""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cofactor

def pairs(a,b,e,last,c):
    g=gcd(a,b)
    if e%g:return
    a//=g;b//=g;e//=g;d=b-a
    if d<=0:return
    p=max(last+1,a//d+1);p+=(1-p)%6
    top=(a+isqrt(a*b-e*d))//d
    if p>top:return
    # (p-1)(q-1) = R-(p+q)+1 is divisible by 36.
    # dR+e = a(p+q+1), hence (d-a)R = 2a-e mod 36a.
    g2=gcd(d-a,36*a)
    if (2*a-e)%g2:return
    mod=36*a//g2
    r=((2*a-e)//g2)*pow((d-a)//g2,-1,mod)%mod
    cls=cofactor.crt_six(r,mod)
    if cls is None:return
    r,mod=cls
    floor=max(p*(p+6),4*a*a//(d*d)+1)
    first=floor+(r-floor)%mod
    c['product windows']+=1
    def remaining(t):
        cap=t*(a*(t+1)-e)//(d*t-a)
        return max(0,(cap-first)//mod+1)
    end=(top-p)//6+1
    if remaining(p)==0:return
    if remaining(p)<=24:
        split=0
    else:
        lo=0;hi=1
        while hi<end and remaining(p+6*hi)>max(24,hi):
            lo=hi;hi*=2
        hi=min(hi,end)
        while lo+1<hi:
            mid=(lo+hi)//2
            if remaining(p+6*mid)>max(24,mid):lo=mid
            else:hi=mid
        split=hi
    det=a*b-e*d
    den=d*p-a
    c['direct first factors']+=split
    for j in range(split):
        if det%den==0:
            v=p+6*j;q,rem=divmod(a+det//den,d)
            if not rem and q>v and q%6==1:yield v,q
        den+=6*d
    if split==end:return
    start=p+6*split;size=remaining(start)
    c['projected discriminants']+=size
    u,rem=divmod(d*first+e,a)
    stride,rem2=divmod(d*mod,a);assert rem==rem2==0
    u-=1;r=first
    for _ in range(size):
        disc=u*u-4*r
        # As p,q are 1 modulo 6, the difference is a multiple of 6.
        if disc>=0 and disc%36==0:
            v=isqrt(disc//36)*6
            if v*v==disc and (u-v)%2==0:
                l=(u-v)//2;h=(u+v)//2
                if start<=l<h and l%6==h%6==1:yield l,h
        u+=stride;r+=mod

def fast_two(ps,m,s,x,c):
    a=(5*x-1)*s;b=6*x*m
    for p,q in pairs(a,b,10,ps[-1],c):
        c['integral pair']+=1
        if cofactor.isprime(p) and cofactor.isprime(q):cofactor.finish(ps+(p,q),x,c)

def controls():
    c=Counter();n=0
    for j,p in enumerate(cofactor.P[:35]):
        for q in cofactor.P[j+1:j+16]:
            nprod=p*q;t=p+q+1;g=gcd(t,nprod)
            if 10%g:continue
            a=10//g*pow(t//g,-1,nprod//g)%(nprod//g)+nprod
            d=(a*t-10)//nprod
            assert (p,q) in set(pairs(a,a+d,10,7,c))
            n+=1
    print('Positive controls:',n,dict(c),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    if sys.argv[1]=='controls':controls()
    else:
        cofactor.two=fast_two
        cofactor.run_prefix(int(sys.argv[1]),tuple(map(int,sys.argv[2].split(','))))

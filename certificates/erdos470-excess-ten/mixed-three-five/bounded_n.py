"""Exhaust all n up to an inclusive bound across all exponents and support sizes."""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cofactor import P, bounded, crt_six, finish, isprime, powers, support


def iroot(n,r):
    if r==1:return n
    if r==2:return isqrt(n)
    hi=1<<((n.bit_length()+r-1)//r);lo=hi//2
    if lo**r>n:lo=0
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**r<=n:lo=mid
        else:hi=mid
    return lo

def known(ps,h,s,r,x,rc,sc,c):
    last=ps[-1] if ps else 7
    if r==1:
        if rc>last and rc%6==1 and sc==rc+1 and isprime(rc):finish(ps+(rc,),x,c)
        return
    if r==2:
        u=sc-rc-1;disc=u*u-4*rc
        if u<0 or disc<0:return
        v=isqrt(disc);p=(u-v)//2;q=(u+v)//2
        if v*v==disc and (u-v)%2==0 and last<p<q and p%6==q%6==1:
            c['integral pair']+=1
            if isprime(p) and isprime(q):finish(ps+(p,q),x,c)
        return
    for p in support(last+1,iroot(rc,r),h,s):
        if rc%p==0 and sc%(p+1)==0:
            known(ps+(p,),h*p,s*(p+1),r-1,x,rc//p,sc//(p+1),c)

def visit(ps,h,s,r,x,cap,c):
    a=(5*x-1)*s;b=6*x*h;d=b-a
    if d<=0:return
    last=ps[-1] if ps else 7
    low=max(last+1,a//d+1) if r>1 else last+1
    low+=(1-low)%6
    if low**r>cap:return
    if r==1:
        q,rem=divmod(a-10,d)
        if not rem and low<=q<=cap and q%6==1 and isprime(q):finish(ps+(q,),x,c)
        return
    g=gcd(a<<r,b)
    if 10%g:return
    step=(a<<r)//g
    res=(-10//g)*pow(b//g,-1,step)%step
    pair=crt_six(res,step)
    if pair is None:return
    res,step=pair
    # D R = A*(sum of all the lower symmetric functions) - 10.
    # The r degree-(r-1) terms have sum at least r*R^((r-1)/r);
    # the other terms contribute at least 1 and A>10.
    floor=max(prod(low+6*i for i in range(r)),(r*a)**r//d**r+1)
    assert a>10
    first=floor+(res-floor)%step
    if first>cap:
        c['empty product windows']+=1
        return
    count=1+(cap-first)//step
    high=iroot(cap,r)
    if count<=16 and (r==2 or high<10000):
        for rc in range(first,cap+1,step):
            sc,rem=divmod(b*rc+10,a);assert not rem
            c['known products']+=1
            known(ps,h,s,r,x,rc,sc,c)
        return
    if r==2:
        p=low;high=min(high,(a+isqrt(a*b-10*d))//d)
        while p<=high:
            num=a*(p+1)-10;den=d*p-a
            top=min(cap,p*num//den)
            if first>top:return
            if (top-first)//step<48:
                for rc in range(first,top+1,step):
                    c['pair discriminants']+=1
                    sc,rem=divmod(b*rc+10,a);assert not rem
                    known(ps,h,s,2,x,rc,sc,c)
                return
            q,rem=divmod(num,den)
            if not rem and p*q<=cap and p<q and q%6==1 and isprime(p) and isprime(q):
                finish(ps+(p,q),x,c)
            p+=6
        return
    c['split nodes']+=1
    for p in bounded(h,s,low-1,r,a,b):
        if p>high:break
        visit(ps+(p,),h*p,s*(p+1),r-1,x,cap//p,c)

def run(cap,only=0):
    assert cap>0
    for k in range(2,len(P),2):
        if 3*25*prod(P[:k])>cap:break
        if only and k!=only:continue
        c=Counter()
        for x in powers(cap//(3*prod(P[:k]))):
            visit((),1,1,k,x,cap//(3*x),c)
        assert not c['prime witnesses']
        print('COMPLETED',cap,k,dict(c),flush=True)
    print('FINAL',cap,only,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=ArgumentParser();ap.add_argument('decimal_exponent',type=int);ap.add_argument('--k',type=int,default=0);args=ap.parse_args()
    run(10**args.decimal_exponent,args.k)

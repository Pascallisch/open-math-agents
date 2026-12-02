"""A bounded replay in the coordinate t=(5*sigma(m)-6m)/2."""
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bounded_sum import nextpr,prime,primes,terminal

def recover(last,r,n,sigma):
    if r==2:
        u=sigma-n-1;disc=u*u-4*n
        if u<0 or disc<0:return
        v=isqrt(disc);p=(u-v)//2;q=(u+v)//2
        if v*v==disc and (u-v)%2==0 and last<p<q and p%6==q%6==1 and prime(p) and prime(q):
            yield p,q
        return
    for p in nextpr(last+1):
        if p**r>n:break
        if n%p==0 and sigma%(p+1)==0:
            for more in recover(p,r-1,n//p,sigma//(p+1)):yield (p,)+more

def visit(ps,h,s,r,x,tmax,c):
    last=ps[-1] if ps else 7
    a=(5*x-1)*s;b=6*x*h;d=b-a
    if d<=0 or 10%gcd(a,b):return
    lo=max(last+1,a//d+1);lo+=(1-lo)%6
    minr=prod(lo+6*j for j in range(r));maxr=((5*x-1)*tmax-25)//(3*h)
    if minr>maxr or a*(lo+1)**r<=b*lo**r:return
    half=1<<(r-1)
    coef=6*x*h-half*s*(5*x-1)
    rhs=30*h+half*s*(3*h-25)
    mod=54*half*h*s
    g=gcd(coef,mod)
    if rhs%g:return
    mod//=g
    t0=(rhs//g)*pow(coef//g,-1,mod)%mod
    low=(3*h*minr+25+5*x-2)//(5*x-1)
    first=low+(t0-low)%mod
    if first>tmax:
        c['empty parameter progressions']+=1;return
    count=(tmax-first)//mod+1
    if count<24 and (r==2 or 2000**r>=maxr):
        for t in range(first,tmax+1,mod):
            tail,rem=divmod((5*x-1)*t-25,3*h);sig,rem2=divmod(2*x*t-10,s)
            assert rem==rem2==0
            c['reconstructed parameters']+=1
            if tail<=0 or sig<=tail:continue
            for rest in recover(last,r,tail,sig):record(ps+rest,x,c)
        return
    if r==2:
        for p,q in terminal(a,d,lo,maxr,c):record(ps+(p,q),x,c)
        return
    c['support splits']+=1
    for p in nextpr(lo):
        if p**r>maxr or a*(p+1)**r<=b*p**r:break
        if s*(p+1)%25 and gcd(h,p+1)==1:visit(ps+(p,),h*p,s*(p+1),r-1,x,tmax,c)

def record(ps,x,c):
    n=3*x*prod(ps);sigma=(5*x-1)*prod(p+1 for p in ps)
    assert sigma==2*n+10
    c['answers']+=1;print('WITNESS',n,ps,x,flush=True)

def run(bound):
    for k in range(2,len(primes),2):
        minm=prod(primes[:k])
        if 75*minm>bound:break
        c=Counter();x=25
        while 3*x*minm<=bound and 5*x*x-26*x<=bound:
            tmax=(bound//x+25)//(5*x-1)
            visit((),1,1,k,x,tmax,c);x*=25
        assert c['answers']==0
        print('COMPLETE',bound,k,dict(c),flush=True)
    print('FINAL',bound,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(10**int(sys.argv[1]))

"""Search excess 10 for n=3·25^a·m, branching on squarefree support first."""
from argparse import ArgumentParser
from bisect import bisect_left
from collections import Counter, deque
from functools import lru_cache
from math import gcd,isqrt,prod

TABLE=2_000_000
flags=bytearray(b'\1')*(TABLE+1)
flags[:2]=b'\0\0'
for j in range(2,isqrt(TABLE)+1):
    if flags[j]:flags[j*j::j]=bytes((TABLE-j*j)//j+1)
P=[p for p in range(13,TABLE,6) if flags[p]]
BASE=[p for p in range(2,TABLE+1) if flags[p]]

@lru_cache(maxsize=10000)
def isprime(n):
    if n<2:return False
    if n<=TABLE:return bool(flags[n])
    if n%2==0:return False
    return all(n%q for q in range(3,isqrt(n)+1,2))

def support(start,stop,m,s):
    idx=bisect_left(P,start)
    for i in range(idx,len(P)):
        p=P[i]
        if p>stop:return
        if gcd(m,p+1)==1 and s*(p+1)%25:yield p
    # No numerical prime ceiling is assumed.
    low=max(start,TABLE+1)
    while low<=stop and low<=TABLE*TABLE:
        hi=min(stop,low+1_199_999,TABLE*TABLE)
        row=bytearray(b'\1')*(hi-low+1)
        for q in BASE:
            if q*q>hi:break
            first=max(q*q,low+(-low)%q)
            if first<=hi:row[first-low::q]=bytes(1+(hi-first)//q)
        for p in range(low+(1-low)%6,hi+1,6):
            if row[p-low] and gcd(m,p+1)==1 and s*(p+1)%25:yield p
        low=hi+1
    p=low+(1-low)%6
    while p<=stop:
        if gcd(m,p+1)==1 and s*(p+1)%25 and isprime(p):yield p
        p+=6

def bounded(m,s,last,left,a,b):
    # All members of a possible extension must be individually compatible
    # with the fixed earlier primes. Consecutive permitted primes give a
    # decreasing upper bound for the product of the next Euler multipliers.
    d=b-a
    high=(b*left-1)//d
    lo=last+1
    seq=support(lo,high,m,s);queue=deque()
    for p in seq:
        queue.append(p)
        if len(queue)<left:continue
        if a*prod(q+1 for q in queue)<=b*prod(queue):return
        yield queue.popleft()
    # The last of the `left` primes may exceed high; high bounds only
    # the first. Pad this final queue optimistically with repeats.
    while queue:
        p=queue.popleft()
        if a*(p+1)**left<=b*p**left:return
        yield p

def powers(cap):
    x=25
    while x<=cap:
        yield x;x*=25

def crt_six(res,mod):
    g=gcd(6,mod)
    if (1-res)%g:return None
    n=6//g
    if n==1:return res,mod
    k=((1-res)//g*pow(mod//g,-1,n))%n
    return res+k*mod,n*mod

def end(ps,m,s,x,c):
    d=x*(6*m-5*s)+s
    if d<=0:return
    q,rem=divmod((5*x-1)*s-10,d)
    if rem or q<=ps[-1] or q%6!=1 or s*(q+1)%25!=15 or gcd(m,q+1)>1:return
    c['last exact quotient']+=1
    if isprime(q):finish(ps+(q,),x,c)

def finish(ps,x,c):
    n=3*x*prod(ps);sig=(5*x-1)*prod(p+1 for p in ps)
    assert sig==2*n+10
    c['prime witnesses']+=1
    print('WITNESS',x,ps,n,flush=True)

def two(ps,m,s,x,c):
    a=(5*x-1)*s;b=6*x*m;d=b-a
    if d<=0:return
    g=gcd(4*a,b)
    if 10%g:return
    modulus=4*a//g
    res=(-10//g)*pow(b//g,-1,modulus)%modulus
    cls=crt_six(res,modulus)
    if cls is None:return
    res,modulus=cls
    p=max(ps[-1]+1,a//d+1);p+=(1-p)%6
    endp=(a+isqrt(a*b-10*d))//d
    if p>endp:return
    c['product windows']+=1
    floor=max(p*(p+6),4*a*a//(d*d)+1)
    first=floor+(res-floor)%modulus
    while p<=endp:
        num=a*(p+1)-10;den=d*p-a;cap=p*num//den
        if cap<first:return
        count=1+(cap-first)//modulus
        if count<=48:
            for r in range(first,cap+1,modulus):
                u,rem=divmod(d*r+10,a);assert rem==0
                u-=1;disc=u*u-4*r;c['product discriminants']+=1
                if disc<0:continue
                h=isqrt(disc);v=(u-h)//2;w=(u+h)//2
                if h*h==disc and (u-h)%2==0 and p<=v<w and v%6==w%6==1:
                    c['integral pair']+=1
                    if isprime(v) and isprime(w):finish(ps+(v,w),x,c)
            return
        q,rem=divmod(num,den);c['near-pole trials']+=1
        if not rem and p<q and q%6==1:
            c['integral pair']+=1
            if isprime(p) and isprime(q):finish(ps+(p,q),x,c)
        p+=6

def fixed(ps,m,s,left,x,c):
    c[f'fixed {left}']+=1
    a=(5*x-1)*s;b=6*x*m
    if b<=a or 10%gcd(a,b):return
    if left==1:end(ps,m,s,x,c);return
    if left==2:two(ps,m,s,x,c);return
    for p in bounded(m,s,max(ps[-1],a//(b-a)),left,a,b):
        fixed(ps+(p,),m*p,s*(p+1),left-1,x,c)

def free(ps,m,s,left,c):
    c[f'free {left}']+=1
    d=6*m-5*s
    assert d!=0
    if d<0:
        for x in powers((s-1)//(-d)):
            fixed(ps,m,s,left,x,c)
        return
    if left==1:
        qmax=(5*s-1)//d
        if qmax<=ps[-1]:return
        for x in powers((s*(qmax+1)+10)//2):end(ps,m,s,x,c)
        return
    if left==2:
        endp=(5*s+isqrt(30*m*s))//d
        if endp<=ps[-1]:return
        if endp-ps[-1]<500:
            for p in support(ps[-1]+1,endp,m,s):free(ps+(p,),m*p,s*(p+1),1,c)
        else:
            h=s*(endp+1)
            for x in powers(max(h,(h*(5*h+1)+10)//2)):
                fixed(ps,m,s,2,x,c)
        return
    for p in bounded(m,s,ps[-1],left,5*s,6*m):
        free(ps+(p,),m*p,s*(p+1),left-1,c)

def run(k,first=0,second=0):
    c=Counter();assert k>=2 and k%2==0
    for p in bounded(1,1,7,k,5,6):
        if first and p!=first:continue
        if second:
            assert k>=4
            for q in bounded(p,p+1,p,k-1,5*(p+1),6*p):
                if q==second:free((p,q),p*q,(p+1)*(q+1),k-2,c)
        else:free((p,),p,p+1,k-1,c)
        print(k,p,'running totals',dict(c),flush=True)
    print('FINAL',k,first,second,dict(c),flush=True)
    assert not c['prime witnesses']

def run_prefix(k,ps):
    if len(ps)>=k or k%2 or k<2:raise ValueError('even k and a proper prefix required')
    m=s=1;last=7
    for p in ps:
        if p<=last or not isprime(p) or p%6!=1:raise ValueError('invalid prime prefix')
        m*=p;s*=p+1;last=p
    c=Counter()
    if gcd(m,s)==1 and s%25:free(ps,m,s,k-len(ps),c)
    print('FINAL PREFIX',k,ps,dict(c),flush=True)
    assert not c['prime witnesses']

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=ArgumentParser(description=__doc__);ap.add_argument('k',nargs='+',type=int);ap.add_argument('--first',type=int,default=0);ap.add_argument('--second',type=int,default=0);ap.add_argument('--prefix',help='comma-separated increasing prime support');args=ap.parse_args()
    for k in args.k:
        if args.prefix:run_prefix(k,tuple(map(int,args.prefix.split(','))))
        else:run(k,args.first,args.second)

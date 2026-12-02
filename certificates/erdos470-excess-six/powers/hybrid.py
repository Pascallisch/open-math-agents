"""Alternative mixed-coordinate terminal checker when both outstanding primes equal 1 mod 6."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit
from collections import Counter
from math import gcd,isqrt
def crt(x,m,y,n):
    """Intersect two residue classes, including non-coprime moduli."""
    g=gcd(m,n)
    if (x-y)%g:return None
    q=n//g
    return x+m*(((y-x)//g)*pow(m//g,-1,q)%q),m*q

def terminal(N,S,last,stats):
    D=2*N-S
    g=gcd(D,S)
    if 6%g:return
    d=D//g;s=S//g;e=6//g
    low=max(last+1,s//d+1)
    low+=(1-low)%6
    high=(s+isqrt(s*(s+d)-d*e))//d
    if low>high:return
    high-=(high-1)%6
    A=crt(e*pow(s,-1,d)%d-1,d,2,6)
    h=gcd(2*N,4*S)
    if A is None or 6%h:return
    B=crt(-((6//h)*pow(2*N//h,-1,4*S//h))%(4*S//h),4*S//h,1,6)
    if B is None:return
    sm,ms=A;pr,mp=B
    def get(x):
        y=(s*(x+1)-e)//(d*x-s)
        T=(x*(s*(x+1)-e))//(d*x-s)
        return x+y,T
    min_sum,min_T=get(high)
    W0=min_sum+(sm-min_sum)%ms
    T0=min_T+(pr-min_T)%mp
    width=(high-low)//6+1
    def counts(x):
        sup,tup=get(x)
        return max(0,(sup-W0)//ms+1),max(0,(tup-T0)//mp+1)
    direct=0
    while direct<width:
        ns,nt=counts(low+6*direct)
        if min(ns,nt)<=max(3,direct):break
        direct=min(width,2*direct+1)
    cut=low+6*direct
    for x in range(low,cut,6):
        y,rem=divmod(s*(x+1)-e,d*x-s)
        assert rem or y<=x or y%6!=1, ('integer pair',N,x,y)
    stats['direct tests']+=direct
    if cut>high:return
    ns,nt=counts(cut)
    if ns<nt:
        trials=((w,(s*(w+1)-e)//d) for w in range(W0,W0+ns*ms,ms))
        stats['sum tests']+=ns
    else:
        trials=(((d*t+e)//s-1,t) for t in range(T0,T0+nt*mp,mp))
        stats['product tests']+=nt
    for w,t in trials:
        disc=w*w-4*t
        if disc>0:
            rt=isqrt(disc)
            x=(w-rt)//2
            assert rt*rt!=disc or (w-rt)%2 or x%6!=1 or not cut<=x<=high, ('integer pair',N,w,t)

def test(a,q=None):
    M=1463;S=1920;x=3**a;r=5;last=19
    if q:
        M*=q;S*=q+1;r-=1;last=q
    stats=Counter()
    if gcd(M,S*(3*x-1))==1:
        audit.two=terminal
        audit.fixed(x*M,((3*x-1)//2)*S,last,r,stats)
    print('a',a,'fourth',q,'nodes',sum(v for k,v in stats.items() if isinstance(k,tuple)), 'counts direct,sum,product',stats['direct tests'],stats['sum tests'],stats['product tests'],flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('require assertions')
    test(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else None)

"""Independent aggregate verification by factoring the product of the shifted prime halves."""
from array import array
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
from flint import fmpz
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four-prime-replay'))
from four_verify import tail

def prime_bank(limit):
    tab=bytearray([1])*(limit+1)
    tab[:2]=bytes(2)
    for n in range(2,isqrt(limit)+1):
        if tab[n]:tab[n*n::n]=bytes((limit-n*n)//n+1)
    return array('I',(p for p in range(7,limit+1,6) if tab[p]))

def compatible_tuples(T,V,r,last):
    fact=fmpz(V).factor()
    assert prod(int(p)**e for p,e in fact)==V and all(p.is_prime() and e>=1 for p,e in fact)
    ds=[1]
    for p,e in fact:ds=[x*int(p)**k for x in ds for k in range(e+1)]
    ds.sort()
    def descend(t,v,left,lo):
        if left==1:
            if 2*v-1==t and t%6==1 and t>lo and fmpz(t).is_prime():yield (t,)
            return
        for i in range(bisect_left(ds,(lo+1)//2+1),len(ds)):
            x=ds[i];p=2*x-1
            if p**left>=t:break
            if x%3!=1 or v%x or t%p or not fmpz(p).is_prime():continue
            for suffix in descend(t//p,v//x,left-1,p):yield (p,)+suffix
    yield from descend(T,V,r,last)

class Audit:
    def __init__(self,ps,limit=None,quota=32):
        self.ps=ps;self.limit=limit;self.quota=quota;self.c=Counter()
    def visit(self,N,S,last,left,history):
        self.c['nodes',left]+=1
        if 2*N<=S or 6%gcd(2*N,2**left*S):return
        a=N//3;b=S//6;d=a-b
        first=max(last+1,b//d+1)
        if self.limit is not None and N*first**left>self.limit:return
        i=bisect_left(self.ps,first)
        minima=[]
        for j in range(i,len(self.ps)):
            p=self.ps[j]
            if 6%gcd(2*N*p,2**(left-1)*S*(p+1))==0:minima.append(p)
            if len(minima)==left:break
        if len(minima)<left:
            # Bounds remain valid past the early sieve. All actual primes
            # are distinct integers equal to 1 modulo 6.
            h=first+(1-first)%6
            minima=list(range(h,h+6*left,6))
        vbase=prod((p+1)//2 for p in minima)
        Tmin=prod(minima)
        if b*2**left*vbase<=a*Tmin:return
        Tmin=max(Tmin,(b*left)**left//d**left+1)
        high=self.limit//N if self.limit else None
        Q=prod(minima[:-1]);H=prod(p+1 for p in minima[:-1])
        if a*Q>b*H:
            top=Q*(b*H-1)//(a*Q-b*H)
            high=top if high is None else min(top,high)
        if high is not None:
            if high<Tmin:return
            # T=1 modulo 6 is exactly 2^r b V = a+1 modulo 6a.
            scale=2**left*b
            mod=3*a
            residue=((a+1)//2)*pow(scale//2,-1,mod)%mod
            lower=max(vbase,(a*Tmin+scale)//scale)
            upper=(a*high+1)//scale
            V=lower+(residue-lower)%mod
            if V+self.quota*mod>upper:
                self.c['shifted leaves',left]+=1
                for v in range(V,upper+1,mod):
                    self.c['shifted products',left]+=1
                    t,rem=divmod(scale*v-1,a)
                    assert rem==0 and t%6==1
                    for suffix in compatible_tuples(t,v,left,last):
                        assert S*prod(p+1 for p in suffix)==2*N*prod(suffix)+6
                        yield history+suffix
                return
        if left==2:
            for r,v in tail(a,b,last,self.c,8000):
                if fmpz(r).is_prime() and fmpz(v).is_prime() and (self.limit is None or N*r*v<=self.limit):
                    yield history+(r,v)
            return
        for j in range(i,len(self.ps)):
            p=self.ps[j]
            if S*(p+1)**left<=2*N*p**left or (self.limit and N*p**left>self.limit):return
            if 6%gcd(2*N*p,2**(left-1)*S*(p+1))==0:
                yield from self.visit(N*p,S*(p+1),p,left-1,history+(p,))
        raise ArithmeticError(('sieve for prefix',history,first))

def controls(ps):
    for seq in ((13,19),(7,19,31),(7,19,31,43),(7,19,31,43,67)):
        t=prod(seq);s=prod(p+1 for p in seq)
        if gcd(t,s)!=1:continue
        v=s//2**len(seq)
        assert seq in list(compatible_tuples(t,v,len(seq),5))
        b=pow(s,-1,t)
        while b%2 or (b*s-1)//t%3:b+=t
        a=(b*s-1)//t
        for cap,want in ((3*a*t,True),(3*a*t-1,False)):
            job=Audit(ps,cap,1000000)
            result=list(job.visit(3*a,6*b,5,len(seq),()))
            assert (seq in result)==want
            if want:assert job.c['shifted products',len(seq)]>0

def main():
    ps=prime_bank(4000000);controls(ps)
    if sys.argv[1]=='magnitude':
        e=int(sys.argv[2]);bound=10**e
        for pref in ((7,11,19),(7,11,31),(7,19,29,31)):
            job=Audit(ps,bound)
            m=prod(pref);s=prod(p+1 for p in pref);left=10-len(pref);a=2
            while 3**a*m*(pref[-1]+1)**left<=bound:
                for hit in job.visit(3**a*m,(3**(a+1)-1)//2*s,pref[-1],left,(a,)+pref):
                    raise ArithmeticError(('prime witness',hit))
                a+=1
            print('bound',bound,'prefix',pref,'exponents through',a-1,'counts',dict(job.c),flush=True)
    else:
        lo,hi=map(int,sys.argv[2:4]);job=Audit(ps);count=0
        for p in ps[bisect_left(ps,lo):]:
            if p>hi:break
            n=3*21686049*p;s=6*21685120*(p+1)
            if gcd(n//3,s//6)!=1:continue
            for hit in job.visit(n,s,p,5,(p,)):raise ArithmeticError(('prime witness',hit,3*21686049*prod(hit)))
            count+=1
            if count%50==0:print('through',p,count,dict(job.c),flush=True)
        print('unbounded six-tail interval',lo,hi,'first primes',count,'counts',dict(job.c),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

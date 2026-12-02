"""Solve the aggregate product congruence before the last pair whenever the tail has few possible products."""
from array import array
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
from flint import fmpz
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four-prime-replay'))
from four import A,B,primes,crt,roots

class Search:
    def __init__(self,bank,limit=None,quota=32):
        self.bank=bank;self.limit=limit;self.quota=quota;self.c=Counter()
    def product_interval(self,a,b,last,left):
        room=self.limit//(3*a) if self.limit is not None else None
        h=max(last+1,b//(a-b)+1);h+=(1-h)%6
        # Every new prime exceeds last, has residue 1 modulo 6, and keeps
        # the proper prefix deficient. Thus these are componentwise lower bounds.
        minima=range(h,h+6*left,6)
        Q=prod(minima[:-1]);R=prod(p+1 for p in minima[:-1])
        lower=Q*minima[-1]
        # Expanding the product and applying AM-GM to its degree-r-1
        # terms gives T > (r*b/(a-b))**r when r >= 2.
        lower=max(lower,(left*b)**left//(a-b)**left+1)
        # At fixed product, the divisor ratio is smallest for equal real
        # prime values. Every further positive integer y with
        # a*y^r+1 < b*(y+1)^r gives T>y^r.
        y=left*b//(a-b)+1
        while a*y**left+1 < b*(y+1)**left:
            lower=max(lower,y**left+1)
            y+=1
        if a*Q>b*R:
            upper=Q*(b*R-1)//(a*Q-b*R)
            room=upper if room is None else min(upper,room)
        return lower,room
    def visit(self,a,b,last,left,prefix):
        self.c['nodes',left]+=1
        if a<=b or gcd(a,b)!=1:return
        low,high=self.product_interval(a,b,last,left)
        if high is not None:
            if low>high:return
            if (left*b)**left>=high*(a-b)**left:return
            m=(2**left)*b
            t0,step=crt(-pow(a,-1,m)%m,m,1,6)
            t=low+(t0-low)%step
            if t+self.quota*step>high:
                self.c['aggregate leaves',left]+=1
                for T in range(t,high+1,step):
                    self.c['candidate products',left]+=1
                    factors=fmpz(T).factor()
                    assert prod(int(p)**e for p,e in factors)==T and all(p.is_prime() for p,e in factors)
                    if len(factors)!=left or any(e!=1 or p<=last or p%6!=1 for p,e in factors):continue
                    self.c['prime tuples',left]+=1
                    ps=tuple(int(p) for p,e in factors)
                    if a*T+1==b*prod(p+1 for p in ps):
                        yield prefix+ps
                return
        if left==2:
            for r,s in roots(a,b,last,self.c,8000):
                if gcd(a*r*s,b*(r+1)*(s+1))==1 and fmpz(r).is_prime() and fmpz(s).is_prime():
                    if self.limit is None or 3*a*r*s<=self.limit:yield prefix+(r,s)
            return
        lower=max(last+1,b//(a-b)+1)
        if self.limit is not None and 3*a*lower**left>self.limit:return
        for j in range(bisect_left(self.bank,lower),len(self.bank)):
            p=self.bank[j]
            if b*(p+1)**left<=a*p**left or (self.limit is not None and 3*a*p**left>self.limit):return
            if gcd(a,p+1)==1 and b%p:
                yield from self.visit(a*p,b*(p+1),p,left-1,prefix+(p,))
        raise ArithmeticError(('prime bank exhausted',prefix,lower))
def controls():
    for ps in ((13,19),(7,19,31),(7,19,31,43),(7,19,31,43,67)):
        T=prod(ps);S=prod(p+1 for p in ps)
        if gcd(T,S)!=1:continue
        b=pow(S,-1,T)
        while b%2 or (b*S-1)//T%3 or gcd(b,(b*S-1)//T)!=1:b+=T
        a=(b*S-1)//T
        repo=Search(tuple(primes(7,100_000)),3*a*T,10**6)
        assert ps in list(repo.visit(a,b,5,len(ps),()))
        assert any(isinstance(k,tuple) and k[0]=='candidate products' for k in repo.c)
        repo.limit-=1
        assert ps not in list(repo.visit(a,b,5,len(ps),()))
def main():
    controls()
    mode=sys.argv[1]
    bank=array('I',primes(7,4_000_000))
    if mode=='magnitude':
        power=int(sys.argv[2]);cap=10**power
        for pref in ((7,11,19),(7,11,31),(7,19,29,31)):
            job=Search(bank,cap)
            m=prod(pref);s=prod(p+1 for p in pref);left=10-len(pref);a=2
            while 3**a*m*(pref[-1]+1)**left<=cap:
                X=3**a;A0=X*m//3;B0=(3*X-1)*s//12
                for hit in job.visit(A0,B0,pref[-1],left,(a,)+pref):
                    raise ArithmeticError(("prime witness",hit,3**a*prod(hit[1:])))
                a+=1
            print('magnitude',power,'prefix',pref,'exponents through',a-1,'counts',dict(job.c),flush=True)
    else:
        lo,hi=map(int,sys.argv[2:4]);job=Search(bank)
        ct=0
        for p in primes(lo,hi):
            if gcd(B*p,A*(p+1))!=1:continue
            for hit in job.visit(B*p,A*(p+1),p,5,(p,)):
                raise ArithmeticError(("prime witness",hit,3*B*prod(hit)))
            ct+=1
            if ct%50==0:print('through',p,'count',ct,'stats',dict(job.c),flush=True)
        print('unbounded six-tail interval',lo,hi,'eligible first primes',ct,'counts',dict(job.c),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""Exact deficient-core inversion with unrestricted fresh primes and even exponents."""
import argparse
from collections import Counter
from functools import lru_cache
import json
from math import gcd,prod
from sympy import isprime, primerange


def sigma_power(p,e):
    return (p**(e+1)-1)//(p-1)


def jacobi(a,n):
    assert n>0 and n%2
    sign=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):sign=-sign
        if n%4==3 and a%4==3:sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0


class Inversion:
    def __init__(self,x,k,s,kernel,local=True,minimum=None,steps=None):
        self.x,self.k,self.s,self.kernel=x,k,s,kernel
        self.lo=s if minimum is None else minimum
        self.steps=steps or {}
        assert (0<self.lo<=s or self.lo<=s<0) and (not local or self.lo==s)
        self.signed=s<0
        self.local=local
        self.bad=[] if not local else [int(l) for l in primerange(3,400)
            if s%l and (x%l==0 or jacobi(kernel*s,l)!=1)]
        self.stat=Counter();self.maxima=Counter();self.hits=[]

    @lru_cache(maxsize=100000)
    def allowed(self,p,e):
        if not self.local:return True
        h=sigma_power(p,e)
        if any(h%l==0 for l in self.bad):return False
        while (g:=gcd(h,self.s))!=1:h//=g
        while h%2==0:h//=2
        return gcd(h,self.x)==1 and jacobi(self.kernel*self.s,h)==1

    def add_hit(self,chosen):
        chosen=sorted(chosen)
        n=prod(p**e for p,e in chosen);sigma=prod(sigma_power(p,e) for p,e in chosen)
        shift=self.x*n-self.k*sigma
        assert self.lo<=shift<=self.s
        self.hits.append((shift,tuple(chosen)))

    def last_power(self,c,sc,chosen,p,emin):
        self.stat['fixed_last']+=1
        d=self.x*c-self.k*sc
        num=self.s-d;den=d*p-self.x*c
        if not den:
            assert self.x*c%p!=0
            return
        if self.lo!=self.s:
            if den>0:
                small=-((d-self.lo)//den); large=(self.s-d)//den
            else:
                small=-((self.s-d)//(-den));large=(d-self.lo)//(-den)
            step=self.steps.get(p,2);mult=p**step;add=(mult-1)//(p-1)
            e=emin;t=(p**e-1)//(p-1)
            while t<=large:
                if t>=small:self.add_hit(chosen+[(p,e)])
                e+=step;t=mult*t+add
            return
        total,rem=divmod(num,den)
        if rem or total<=0:return
        pe=1+(p-1)*total
        e=0
        while pe%p==0:pe//=p;e+=1
        if pe==1 and e>=emin and (e-emin)%self.steps.get(p,2)==0:
            self.add_hit(chosen+[(p,e)])

    def prime_ok(self,p):return self.x%p and (self.k%p or self.s//p>(self.lo-1)//p)

    def state(self,c,sc,chosen,pending,remaining,last):
        self.stat['nodes']+=1
        if not pending and not remaining:
            if self.lo<=self.x*c-self.k*sc<=self.s:self.add_hit(chosen)
            return
        if len(pending)==1 and not remaining:
            self.last_power(c,sc,chosen,*pending[0]);return
        f=prod(p-1 for p,e in pending);rp=prod(p for p,e in pending)
        u=self.k*sc*rp;v=self.x*c*f;j=v-u
        assert j
        cmin=c*prod(p**e for p,e in pending)
        smin=sc*prod(sigma_power(p,e) for p,e in pending)
        dmin=self.x*cmin-self.k*smin
        if dmin<=0:
            if self.signed:
                assert dmin<0
                budget=(-self.lo)//(-dmin)
                if remaining and (last+1)**(2*remaining)<=budget:
                    low,high=last,budget+1
                    while high>low+1:
                        q=(low+high)//2
                        if q**(2*remaining)<=budget:low=q
                        else:high=q
                    for q in primerange(last+1,low+1):
                        p=int(q)
                        if self.prime_ok(p):self.state(c,sc,chosen,pending+[(p,2)],remaining-1,p)
                if not remaining and budget>=1:
                    p,e=pending[0];tail=pending[1:];e0=e
                    while p**(e-e0)<=budget:
                        if self.allowed(p,e):self.state(c*p**e,sc*sigma_power(p,e),chosen+[(p,e)],tail,0,last)
                        e+=self.steps.get(p,2)
            self.stat['abundant_minimum']+=1;return
        if j>0 and remaining:
            if self.signed:assert last+1>remaining
            upper=(remaining*v-1)//j if self.signed else (remaining*v+self.s)//j
            saturated_center=remaining*v//j
            if upper-saturated_center>2:
                # The unseen part is at least q^(2r) for its least base q.
                # (j*q-r*v) q^(2r-1) times the pending minimum product is < s*f.
                low,high=saturated_center,upper+1
                min_pending=cmin//c
                while high>low+1:
                    middle=(low+high)//2
                    if (j*middle-remaining*v)*middle**(2*remaining-1)*min_pending<self.s*f:low=middle
                    else:high=middle
                upper=low
            # I(B)<x/k and every fresh prime supplies at least 1+1/q.
            terminal_floor=self.x*cmin//dmin
            lower=max(last+1,-((-self.lo-self.k*smin)//dmin) if self.signed else terminal_floor)
            if remaining==1:
                if not pending and dmin>self.s:upper=min(upper,terminal_floor)
                if pending and j*(cmin//c)>self.s*f:upper=min(upper,(v-1)//j)
            if upper<lower:return
            if remaining==1 and pending and upper-lower>24:
                # Split the widest exponent uncertainty; the original lower exponent is
                # fixed on one branch and raised on the other. Both partitions are exact.
                pos=min(range(len(pending)),key=lambda i:pending[i][0]**(pending[i][1]+1))
                p,e=pending[pos];tail=pending[:pos]+pending[pos+1:]
                self.stat['terminal_exponent_splits']+=1
                if self.allowed(p,e):
                    self.state(c*p**e,sc*sigma_power(p,e),chosen+[(p,e)],tail,1,last)
                high=pending.copy();high[pos]=(p,e+self.steps.get(p,2))
                self.state(c,sc,chosen,high,1,last)
                return
            self.maxima['prime_upper']=max(self.maxima['prime_upper'],upper)
            self.maxima['prime_interval']=max(self.maxima['prime_interval'],upper-lower+1)
            self.stat['prime_nodes']+=1
            candidates=([lower] if isprime(lower) else []) if lower==upper else primerange(lower,upper+1)
            for q in candidates:
                p=int(q)
                if not self.prime_ok(p):continue
                self.stat['prime_placements']+=1
                if remaining==1 and not pending:
                    self.last_power(c,sc,chosen,p,2);continue
                # Check each fixed lower exponent individually. Every output rule is necessary.
                e=2
                while e<12 and not self.allowed(p,e):e+=2
                self.state(c,sc,chosen,pending+[(p,e)],remaining-1,p)
            return
        if not pending:return
        if j>0:
            # No unseen inputs. All pending powers multiply to at most s*f/j.
            assert not remaining
            if self.signed:return
            top=self.s*f//j
            p,e=pending[0]
            others=prod(q**m for q,m in pending[1:])
            while p**e*others<=top:
                if self.allowed(p,e):self.state(c*p**e,sc*sigma_power(p,e),chosen+[(p,e)],pending[1:],0,last)
                e+=self.steps.get(p,2)
            return
        if self.signed:
            t=min(p for p,e in pending)
            top=(len(pending)*u-self.lo*t*(t-1))//(-j)
        else:top=(len(pending)*u-1)//(-j)
        self.maxima['power_plus_one_upper']=max(self.maxima['power_plus_one_upper'],top)
        self.stat['power_nodes']+=1
        for pos,(p,e0) in enumerate(pending):
            e=e0;pe=p**(e+1)
            while pe<=top:
                if self.allowed(p,e):
                    after=[]
                    for idx,(q,m) in enumerate(pending):
                        if pos==idx:continue
                        while q**(m+1)<=pe:m+=self.steps.get(q,2)
                        after.append((q,m))
                    self.state(c*(pe//p),sc*sigma_power(p,e),chosen+[(p,e)],after,remaining,last)
                step=self.steps.get(p,2);pe*=p**step;e+=step

    def solve(self,r,pending=None,last=2):
        self.state(1,1,[],pending or [],r,last)
        assert len(self.hits)==len(set(self.hits))
        return dict(rank=r,counts=dict(self.stat),maxima=dict(self.maxima),hits=self.hits)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('seed',choices=['314','2','square7','square1']);parser.add_argument('rank',type=int)
    parser.add_argument('--fixed',nargs='*',default=[],help='coprime prime powers as p^e')
    parser.add_argument('--shifts',nargs=2,type=int,metavar=('LO','HI'))
    parser.add_argument('--no-local',action='store_true');o=parser.parse_args()
    x,k,s,kernel={'314':(151875,142142,157,3),'2':(12301875,11529122,1,3),
                  'square7':(4050,3751,7,2),'square1':(26572050,24711991,1,2)}[o.seed]
    fixed=[]
    for card in o.fixed:
        p,e=map(int,card.split('^'));assert isprime(p) and p>2 and x%p and e>0 and e%2==0
        fixed.append((p,e));x*=p**e;k*=sigma_power(p,e)
    lo,hi=o.shifts or (s,s)
    result=Inversion(x,k,hi,kernel,local=not o.no_local and lo==hi,minimum=lo).solve(o.rank)
    print(json.dumps(dict(seed=o.seed,fixed=fixed,x=x,k=k,shifts=[lo,hi],**result),separators=(',',':')))


if __name__=='__main__':main()

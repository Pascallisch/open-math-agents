"""Bound every repeated-three squarefree cofactor, including unknown position of the exceptional prime."""
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt,prod
from array import array
from flint import fmpz
import sys

def prime_bank(limit):
    s=bytearray([1])*(limit+1);s[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if s[p]:s[p*p::p]=bytes((limit-p*p)//p+1)
    return array('I',(p for p in range(7,limit+1,2) if s[p]))

def addprime(p,n,s,exception,wanted):
    return (p%3==1 or (not exception and p%9==wanted)) and s%p and gcd(n,p+1) in (1,3)

def solve_linear(a,r,m):
    g=gcd(a,m)
    if r%g:return None
    q=m//g
    return (r//g)*pow(a//g,-1,q)%q,q

def intersect(x,m,y,n):
    c=solve_linear(m,y-x,n)
    if c is None:return None
    t,u=c
    return x+t*m,u*m

class Search:
    def __init__(self,bank,limit,omega):
        self.ps=bank;self.limit=limit;self.wanted=5 if omega%2 else 2;self.c=Counter()
    def visit(self,n,s,last,left,exc,path):
        self.c['nodes',left]+=1
        d=2*n-s
        if d<=0 or 6%gcd(2*n,2**left*s):return
        if left==1:
            p,rem=divmod(s-6,d)
            if (not rem and p>last and n*p<=self.limit and addprime(p,n,s,exc,self.wanted)
                and (exc or p%3==2) and fmpz(p).is_prime()):yield path+(p,)
            return
        if left==0:
            if s==2*n+6 and exc:yield path
            return
        room=self.limit//n
        low=max(last+1,s//d+1)
        if low**left>room:return
        # At least these ordered primes; when no exceptional is fixed the
        # componentwise lower bound may use more than one exceptional.
        i=bisect_left(self.ps,low);mins=[]
        for j in range(i,len(self.ps)):
            p=self.ps[j]
            if addprime(p,n,s,exc,self.wanted):mins.append(p)
            if len(mins)==left:break
        if len(mins)!=left:
            h=low+(1-low)%2;mins=list(range(h,h+2*left,2))
        tmin=prod(mins)
        if tmin>room or s*prod(p+1 for p in mins)<=2*n*tmin:return
        tmin=max(tmin,(s*left)**left//d**left+1)
        Q=prod(mins[:-1]);R=prod(p+1 for p in mins[:-1])
        if 2*n*Q>s*R:
            room=min(room,Q*(s*R-6)//(2*n*Q-s*R))
        if tmin>room:return
        # The excess equation gives 2nT = -6 modulo 2^r*s. The
        # remaining product is 5 mod 6 until the unique exceptional is fixed.
        prog=solve_linear(2*n,-6,(2**left)*s)
        if prog is None:return
        prog=intersect(*prog,1 if exc else 5,6)
        if prog is None:return
        x,step=prog
        start=tmin+(x-tmin)%step
        if left==2 or start+20*step>room:
            self.c['aggregate leaves',left]+=1
            for t in range(start,room+1,step):
                self.c['candidate products',left]+=1
                fs=fmpz(t).factor()
                assert prod(int(p)**e for p,e in fs)==t and all(p.is_prime() for p,e in fs)
                if len(fs)!=left or any(e!=1 or p<=last for p,e in fs):continue
                tail=tuple(int(p) for p,e in fs)
                if sum(p%3==2 for p in tail)!=(not exc):continue
                if any(p%3!=1 and p%9!=self.wanted for p in tail):continue
                self.c['prime tuples',left]+=1
                if s*prod(p+1 for p in tail)==2*n*t+6:yield path+tail
            return
        for j in range(i,len(self.ps)):
            p=self.ps[j]
            if p**left>self.limit//n or s*(p+1)**left<=2*n*p**left:return
            if addprime(p,n,s,exc,self.wanted):
                yield from self.visit(n*p,s*(p+1),p,left-1,exc or p%3==2,path+(p,))
        raise ArithmeticError(('early prime bank ended',path,left,low))

def controls(ps):
    # The same excess equation permits synthetic coefficient pairs with a
    # known suffix. Test both positions of the unique exceptional prime.
    for tail,k,exc in (((11,19),2,False),((7,19,23),3,False),((7,11,19,31),4,False),
                       ((13,19),4,True),((7,19,31),4,True),((7,19,31,43),6,True)):
        t=prod(tail)
        f=prod(p+1 for p in tail)
        g=gcd(f,18*t)
        if 6%g:continue
        step=18*t//g
        s=(6//g)*pow(f//g,-1,step)%step+4*step
        n=(s*f-6)//(2*t)
        assert n%9==0 and s*f==2*n*t+6
        for bound,expected in ((n*t,True),(n*t-1,False)):
            job=Search(ps,bound,k)
            assert (tail in list(job.visit(n,s,5,len(tail),exc,())))==expected


def main():
    e=int(sys.argv[1]);limit=10**e
    ps=prime_bank(4000000)
    controls(ps)
    kmax=0;m=1
    for p in ps:
        if 9*m*p>limit:break
        kmax+=1;m*=p
    begin=int(sys.argv[2]);end=int(sys.argv[3]) if len(sys.argv)>3 else kmax
    for k in range(begin,min(kmax,end)+1):
        M=prod(ps[:k]);a=2;job=Search(ps,limit,k)
        while 3**a*M<=limit:
            n=3**a;s=(3*n-1)//2
            for hit in job.visit(n,s,5,k,False,()):
                print('WITNESS',n*prod(hit),'exponent',a,'cofactor',hit,flush=True)
                raise ArithmeticError('odd weird witness')
            a+=1
        print('limit 10^',e,'global crude k maximum',kmax,'k',k,'exponents through',a-1,dict(job.c),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

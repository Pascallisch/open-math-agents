"""Certify the small-divisor half of the hybrid last-factor bound with Lucas proofs."""
import argparse
from collections import Counter
from functools import lru_cache
import json
from math import gcd,isqrt,prod
from pathlib import Path
from check_s import A,B,primes_through,prime_interval,direct

def geometry(exponent,width):
    threshold=10**exponent
    assert A//(B-A)==105661 and A*500001**4<B*500000**4
    for p in primes_through(500000):
        if p<=105661 or gcd(p+1,B)>1:
            continue
        h=A*(p+1)
        g=B*p-h
        lo=max(p,h//g)+1
        end=(3*h+4*h//p)//g
        if lo>end:
            continue
        assert threshold>h*(end+1)
        middle=min(end,lo+width-1)
        candidates=0
        if middle<end:
            limits=[]
            for t in (middle+1,end):
                b=h*(t+1)
                d=g*t-h
                limits.append((b*(b+d)-d)//(d*threshold-b))
            candidates=max(limits)
        yield p,h,g,lo,middle,end,candidates

def generator(exponent,width,dest):
    from flint import fmpz
    factors={}
    proofs={}
    @lru_cache(None)
    def factor(n):
        f=tuple(sorted((int(v),int(e)) for v,e in fmpz(n).factor()))
        assert prod(v**e for v,e in f)==n
        return f
    def prove(n):
        if n<1000 or str(n) in proofs:
            return
        fac=factor(n-1)
        for u,e in fac:
            prove(u)
        for v in range(2,n):
            if pow(v,n-1,n)==1 and all(gcd(pow(v,(n-1)//u,n)-1,n)==1 for u,e in fac):
                proofs[str(n)]=[v,fac]
                return
        raise RuntimeError(('Lucas proof failed',n))
    for p,h,g,lo,middle,end,max_x in geometry(exponent,width):
        for x in range(1,max_x+1,2):
            if gcd(x,h*(h+g))>1:
                continue
            target=h*(h+g)+g*x
            fac=factor(target)
            for u,e in fac:
                prove(u)
            factors[f'{p} {x}']=fac
    result={'exponent':exponent,'width':width,'factors':factors,'proofs':proofs}
    tmp=dest.with_suffix('.tmp')
    tmp.write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
    tmp.replace(dest)
    print('exponent',exponent,'width',width,'factorizations',len(factors),'Lucas proof nodes',len(proofs),flush=True)

def checker(path,full):
    rec=json.loads(path.read_text())
    exponent=rec['exponent']
    width=rec['width']
    assert 25<=exponent<=40 and 1<=width<10**9
    threshold=10**exponent
    counts=Counter()
    small=primes_through(80000)
    seen=set()
    def factor(n,record):
        f=[(int(u),int(e)) for u,e in record]
        assert len(f)==len({u for u,e in f}) and f
        assert all(2<=u<=n and 0<e<=n.bit_length() and prime(u) for u,e in f)
        assert prod(u**e for u,e in f)==n
        return f
    @lru_cache(None)
    def prime(n):
        if n<1000:
            return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
        w,record=rec['proofs'][str(n)]
        assert 1<w<n
        for u,e in factor(n-1,record):
            assert gcd(pow(w,(n-1)//u,n)-1,n)==1
        assert pow(w,n-1,n)==1
        return True
    def small_roots(h,g,x,start,end,divs):
        for d in divs:
            if (d+h)%g:
                continue
            q=(d+h)//g
            if q<start or q>end:
                continue
            b=h*(q+1)
            r,rem=divmod(b+x,d)
            if rem or r<=q or r%2==0:
                continue
            s,rem=divmod(b*(r+1)-1,x)
            if rem or s<=r or s%2==0:
                continue
            assert d*r*s==b*(r+s+1)-1
            yield q,r,s
    assert (3,9,79) in list(small_roots(2,1,1,3,9,[1,7]))
    for p,h,g,lo,middle,end,max_x in geometry(exponent,width):
        if full:
            # The upward quadratic K-(d*S-b) is bounded above by its endpoint maximum.
            # Thus a dyadic bin with two negative endpoint values has no x>=1.
            left=lo
            step=1
            while left<=middle:
                right=min(middle,left+step-1)
                expressions=[]
                for q in (left,right):
                    d=g*q-h
                    b=h*(q+1)
                    expressions.append(b*(b+d)-d-d*threshold+b)
                if max(expressions)>=0:
                    counts['direct q integers']+=right-left+1
                    assert isqrt(right)<80000
                    for l in range(left,right+1,100000):
                        for q in prime_interval(l,min(right,l+99999),small):
                            if gcd(q+1,B)>1:
                                continue
                            counts['direct admissible pairs']+=1
                            for r,s in direct(q,h*(q+1),g*q-h,threshold,counts):
                                raise RuntimeError(('ordered odd roots',p,q,r,s))
                left=right+1
                step*=2
        if max_x:
            counts['small-x first primes']+=1
        for x in range(1,max_x+1,2):
            if gcd(x,h*(h+g))>1:
                continue
            key=f'{p} {x}'
            target=h*(h+g)+g*x
            f=factor(target,rec['factors'][key])
            divs=[1]
            for t,e in f:
                divs=[u*t**j for u in divs for j in range(e+1)]
            counts['small-x factorizations']+=1
            counts['small-x divisors']+=len(divs)
            seen.add(key)
            for q,r,s in small_roots(h,g,x,middle+1,end,divs):
                if s>=threshold and gcd(q+1,B)==1 and all(q%t for t in small if t*t<=q):
                    raise RuntimeError(('ordered odd roots',p,q,r,s))
    assert seen==set(rec['factors'])
    print('exponent',exponent,'width',width,'full',full,dict(counts),'Lucas proof nodes',len(rec['proofs']),'ordered odd completions 0',flush=True)

if __name__=='__main__':
    assert __debug__
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='command',required=True)
    gen=sub.add_parser('generate');gen.add_argument('exponent',type=int);gen.add_argument('width',type=int);gen.add_argument('file',type=Path)
    audit=sub.add_parser('check');audit.add_argument('file',type=Path);audit.add_argument('--full',action='store_true')
    args=ap.parse_args()
    if args.command=='generate':
        generator(args.exponent,args.width,args.file)
    else:
        checker(args.file,args.full)

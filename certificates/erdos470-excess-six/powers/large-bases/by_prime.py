"""Test excess six by fixing every prime but the greatest and eliminating the power of three."""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from itertools import count
from math import gcd,isqrt
from pathlib import Path
import json


def sieve(limit):
    flags=bytearray([1])*(limit+1)
    flags[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:flags[p*p::p]=bytes((limit-p*p)//p+1)
    return [i for i in range(7,limit+1,2) if flags[i]]


def prefixes(P):
    primes=sieve(P)
    def walk(B,V,i,factors):
        if gcd(B,V)>1 or V%9==0 or 13*V>=18*B:
            return
        c=3*V-4*B
        assert c!=0
        if c>0:
            X=9
            while 3*X*c<V:X*=3
            n,d=(3*X-1)*V,2*X*B
        else:n,d=3*V,2*B
        assert n<2*d
        lim=(n+isqrt(2*d*n))//(2*d-n)
        last=factors[-1] if factors else 5
        if lim>last:
            yield B,V,factors,last,lim
        for j in range(i,len(primes)):
            p=primes[j]
            yield from walk(B*p,V*(p+1),j+1,factors+(p,))
    yield from walk(1,1,0,())


def search(P,above=0):
    rows=[row for row in prefixes(P) if row[3]>above]
    largest=max(row[-1] for row in rows)
    primary=sieve(largest)
    ct=Counter(prefixes=len(rows),penultimate_limit=largest)
    for B,V,ps,last,lim in rows:
        for p in primary[bisect_right(primary,last):bisect_right(primary,lim)]:
            H=B*p
            S=V*(p+1)
            if gcd(H,S)>1 or S%9==0:
                continue
            ct['eligible_penultimate']+=1
            C=3*S-4*H
            assert C!=0
            maximum=(S-1)//C if C>0 else S*((3*S-1)//(-C)+1)+12
            X=9
            for a in count(2):
                if X>maximum:break
                ct['exponent_trials']+=1
                ct['largest_exponent']=max(a,ct['largest_exponent'])
                q,rem=divmod(3*S*X-S-12,S-C*X)
                if rem==0 and q>p:
                    ct['integral']+=1
                    assert (3*X-1)*S*(q+1)==4*X*H*q+12
                    if gcd(q,3*H)==1:
                        found=dict(a=a,small=ps,p=p,q=str(q),integer=str(X*H*q))
                        Path(__file__).with_name('ALERT.json').write_text(json.dumps(found)+'\n')
                        raise ArithmeticError('Integral terminal candidate in ALERT.json. Verify primality.')
                X*=3
    print('small-prime ceiling',P,'prefix maximum above',above,'counts',dict(ct),'integral terminals',ct['integral'],flush=True)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('ceiling',type=int)
    parser.add_argument('--above',type=int,default=0,help='only revisit prefixes whose largest small prime exceeds this bound')
    args=parser.parse_args()
    for H,S,X,E,q in ((5,6,27,30,7),(35,48,9,558,11)):
        # These two actual odd abundant integers exercise opposite signs of 3*S-4*H.
        assert divmod(3*S*X-S-2*E, S-(3*S-4*H)*X)==(q,0)
        assert (3*X-1)*S*(q+1)==4*X*H*q+2*E
    if Path(__file__).with_name('ALERT.json').exists():raise SystemExit('Inspect the existing candidate first.')
    search(args.ceiling,args.above)

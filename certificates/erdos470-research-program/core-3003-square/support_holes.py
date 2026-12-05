"""All full consecutive prime runs plus one extra prime, using unknown even exponents."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import isqrt
import json

V=3003**2
Y=2*(V-832)
X=22022
K=X-1


def primes_through(n):
    b=bytearray(b'\x01')*(n+1)
    b[:2]=b'\x00\x00'
    for i in range(2,isqrt(n)+1):
        if b[i]:
            b[i*i:n+1:i]=b'\x00'*((n-i*i)//i+1)
    return b


def search(verbose):
    flags=primes_through(Y)
    pool=[p for p in range(V+1,Y+1) if flags[p]]
    stats=Counter()
    survivors=[]
    end=0
    R=F=1
    for start,first in enumerate(pool):
        # At the first eligible end, mu first exceeds V or G has already fallen through 1.
        while end<len(pool) and X*F<=V*(X*F-K*R):
            p=pool[end];R*=p;F*=p-1;end+=1
        if X*F<=V*(X*F-K*R):
            break
        j=end
        R0=R;F0=F
        while True:
            numerator=X*F0
            denominator=numerator-K*R0
            if denominator<=0 or numerator>=(Y+1)*denominator:
                break
            if 410<=j-start+1<=818 and j>start:
                stats['integer_windows']+=1
                t,rem=divmod(numerator,denominator)
                if rem>0 and 1000*rem<denominator and V<t<=Y:
                    stats['near_integer']+=1
                    if flags[t] and not first<=t<=pool[j-1]:
                        stats['fresh_primes']+=1
                        passes=rem*V**3<(j-start+1)*K*R0*t
                        if passes:
                            stats['passes_uniform']+=1
                        if passes or verbose:
                            survivors.append(dict(start=start,stop=j,first=first,last=pool[j-1],
                                extra=t,passes_uniform=passes,displacement=float(Fraction(rem,denominator))))
            if j==len(pool):break
            p=pool[j];R0*=p;F0*=p-1;j+=1
        assert end>start
        R//=first; F//=first-1
    print(json.dumps(dict(primes=len(pool),intervals=len(pool)*(len(pool)+1)//2,counts=stats,rows=survivors),separators=(',',':')))


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--verbose',action='store_true')
    search(parser.parse_args().verbose)

"""Second traversal: prescribe p, enumerate divisors of 6p²+3p−1, then use smallest residual prime."""
from collections import Counter
from fractions import Fraction
from math import gcd, prod
import json
import sys
from sympy import divisors, primerange, isprime, factorint


def inputs(cap):
    for p0 in primerange(7,2*cap):
        p=int(p0)
        m=6*p*p+3*p-1
        for d0 in divisors(m):
            d=int(d0)
            if (3*p+3-d)%2 or (m//d-2*p-1)%2:
                continue
            a=(3*p+3-d)//2
            q=(m//d-2*p-1)//2
            if 7<=a<=cap and a%2 and a+2<=p<q<2*a and gcd(a,p*q)==1 and isprime(q):
                assert (3*p-2*a+3)*(3*q-2*a+3)==(2*a-3)**2+3*(a-2)
                yield a,p,q


def check(a,p,q,target=None):
    target=2*a-3 if target is None else target
    root=Fraction(target,a)
    queue=[(root,frozenset(),1)]
    hits=[]; states=0
    while queue:
        remaining,used,core=queue.pop()
        states+=1
        if remaining==1:
            hits.append(core)
            continue
        if remaining<1:
            continue
        den=remaining.denominator
        assert den>1
        if gcd(den,core*p*q*2)!=1:
            continue
        factors=factorint(den)
        if any((a-1)*(int(k)**(int(v)+(int(v)%2)))>=2*a*p*q for k,v in factors.items()):
            continue
        r=int(min(factors))
        if r in used or r in (p,q,2):
            continue
        power=r*r; sigma=power+r+1
        # Build each consecutive pair of exponents directly, without the primary floor tests.
        while (a-1)*(sigma-1)<2*a*p*q:
            nxt=remaining*Fraction(power,sigma)
            if nxt.denominator%r:
                queue.append((nxt,used|{r},core*power))
            power*=r*r
            sigma=sigma*r*r+r+1
    return states,hits


if __name__=='__main__':
    cap=int(sys.argv[1]) if len(sys.argv)>1 else 100000
    assert (3*13*61)**2 in check(61,101,103,97)[1]
    rows=sorted(inputs(cap));assert len(rows)==len(set(rows))
    hits=[];states=0
    for a,p,q in rows:
        count,cores=check(a,p,q);states+=count
        hits.extend((a,p,q,m) for m in cores)
    print(json.dumps(dict(cap_a=cap,tuples=len(rows),states=states,first=rows[:10],
                          largest=rows[-1],hits=hits,positive_control=(3*13*61)**2),indent=2))

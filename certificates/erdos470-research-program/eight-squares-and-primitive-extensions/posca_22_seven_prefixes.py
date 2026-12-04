"""Bound the proposed seven-prime lead using distinct eligible future primes."""

from math import gcd,prod
import json
from sympy import factorint,primerange
from audit_posca_22 import limits


def next_choices(c, prefix):
    K=142*sum(11**j for j in range(c+1))
    L=1875*11**(c-1)
    eligible=[p for p in primerange(23,2000) if K%p and
              all(pow(-L,(q-1)//2,q)==1 for q in factorint(p*p+p+1))]
    A=K*prod(p*p+p+1 for p in prefix)
    B=L*prod(p*p for p in prefix)
    r=7-len(prefix)
    lo,hi=limits(A,B,prefix[-1] if prefix else 22,r)
    candidates=[p for p in eligible if lo<=p and A%p and gcd(B,p*p+p+1)==1]
    rows=[]
    for i,p in enumerate(candidates):
        if p>hi:
            break
        future=candidates[i:i+r]
        assert len(future)==r
        left=A*prod(q*q+q+1 for q in future)
        right=B*prod(q*q for q in future)
        rows.append([p,future,left>right])
    assert hi<2000 and candidates[-1]>hi
    return dict(c=c,prefix=prefix,lower=lo,upper=hi,choices=[p for p,qs,ok in rows if ok],rows=rows)


if __name__=="__main__":
    prefixes=[(),(23,),(23,41),(23,41,101),(23,41,131),(23,41,173)]
    print(json.dumps([next_choices(c,prefix) for c in (2,6) for prefix in prefixes],
                     separators=(",",":")))

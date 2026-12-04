"""Fourth-shift quintic filters, exact reciprocal tails, and surviving prime construction."""
from fractions import Fraction as F
from itertools import product
from math import isqrt,prod
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from smooth_target import prep

def coordinate(x,p):
    if p==25:
        return (1,6,11,16,21).index(pow(x,4,25))
    h=(p-1)//5
    base=next(pow(u,h,p) for u in range(2,p) if pow(u,h,p)!=1)
    return [pow(base,i,p) for i in range(5)].index(pow(x,h,p))

def bound(s,X):
    Q=(2,3,s,19);P,f,U,T=prep(Q)
    extra=F(2*X,2*X-1)*prod(F(q,q-1) for q in Q[1:])/(X-1)
    high=U/(1-extra)
    rows=[p for p in f if p%5==1 and high*p<2*(p+1)]
    opts=[(p,) for p in rows] if s==7 else [(11,),(31,),(71,),(151,191)]
    worst=max(high*prod(F(p,p+1) for p in cut) for cut in opts)
    assert worst<2 and high*5<12
    return dict(X=X,rows=rows,upper_decimal_ceiling=(10**9*high.numerator+high.denominator-1)//high.denominator,deleted_ceiling=(10**9*worst.numerator+worst.denominator-1)//worst.denominator)
def group(s,rows):
    Q=(2,3,s,19)
    V=tuple(product(range(5),repeat=4))
    columns={tuple(sum(ei*coordinate(q,p) for ei,q in zip(v,Q))%5 for p in rows):v for v in V}
    assert len(columns)==625
    return columns

def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))
def search(s,lo,hi,rows):
    A=group(s,rows)
    passed=[]
    for p in range(lo+(lo%2==0),hi+1,2):
        if any(p==x for x in rows) or not prime(p):continue
        v=A.get(tuple(coordinate(p,t) for t in rows))
        if v is not None and (coordinate(p,25)-sum(e*coordinate(q,25) for e,q in zip(v,(2,3,s,19))))%5:
            passed.append((p,v))
    return passed
if __name__=='__main__':
    out={f'7-{X}':bound(7,X) for X in (1000,2500,10000,100000)}
    out['13-2500']=bound(13,2500)
    out['first_support_solutions']=search(7,1000,9999,out['7-1000']['rows'])
    out['second_support_solutions']=search(7,10000,29999,out['7-10000']['rows'])
    print(json.dumps(out))

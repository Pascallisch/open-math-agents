"""Encode necessary character equations in the variables indicating omitted primes."""
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import argparse,json

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def encode(planted,magnitude,required):
    facts={3:6,13:1,1471:4,8125931461:2}
    assert all(prime(p) for p in facts)
    b=prod(p**e for p,e in facts.items())
    sig=prod(sum(p**i for i in range(e+1)) for p,e in facts.items())
    data=[json.loads(line) for line in Path(__file__).with_name('menu.jsonl').read_text().splitlines()]
    assert len({p for p,_ in data})==len(data)==77
    assert all(prime(p) and b%p for p,_ in data)
    saturated=Fraction(sig,b)*prod(Fraction(p,p-1) for p,_ in data)
    assert required>1 and required<2 and magnitude>0
    # log(saturated/required)<=saturated/required-1. The omitted
    # contribution log(p/(p-1)) is >= 1/p by integrating 1/x.
    scale=10**13
    budget=(scale*(saturated/required-1)).__floor__()+1
    cost=lambda p:scale//p
    # Put compulsory inputs first, then branch on inputs with many rules.
    data.sort(key=lambda z:(cost(z[0])<=budget,-len(z[1]),z[0]))
    ps=[p for p,_ in data]
    n=len(ps)
    dropped={18379,19309,19927} if planted else set()
    assert not planted or (dropped<=set(ps) and sum(cost(p) for p in dropped)<=budget)
    print(n,budget)
    for p in ps:print(p,cost(p))
    def row(owner,l):
        if (l-1)%13:return
        assert gcd(b*prod(ps),l)==1
        h=(l-1)//13
        assert h%2==0
        z=next(v for i in range(2,1000) if (v:=pow(i,h,l))!=1 and pow(v,13,l)==1)
        logs={pow(z,i,l):i for i in range(13)}
        assert len(logs)==13
        # No primality assumption on l is needed for this group calculation.
        coeff=[logs[pow(p,h,l)] for p in ps]
        # A/B is a product with exponent -1 modulo 13 after projection.
        # Write y=1 for omitted, so log(12/B)=sum(-1+y_i)*log(p_i).
        rhs=(logs[pow(magnitude*pow(2*b,-1,l),h,l)]+sum(coeff))%13
        if planted:rhs=sum(v for p,v in zip(ps,coeff) if p in dropped)%13
        print(owner,rhs,*coeff)
    assert sig%1093==0
    row(-1,1093)
    for i,(p,fs) in enumerate(data):
        geom=sum(p**j for j in range(13))
        assert prod(l**e for l,e in fs)==geom
        for l,e in fs:
            assert l>1 and e>0 and geom%l==0
            row(i,l)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--plant',action='store_true')
    p.add_argument('--magnitude',type=int,default=24)
    p.add_argument('--threshold',type=Fraction,default=Fraction(1999,1000))
    args=p.parse_args()
    encode(args.plant,args.magnitude,args.threshold)

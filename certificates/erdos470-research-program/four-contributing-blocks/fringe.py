"""Check the two large third-prime projections and the interval induction constants."""
import json
import sys
from itertools import product
from math import gcd,prod
from pathlib import Path
from orthants import F, small, ratio

def sums_of_divisors(n):
    bits=1
    for d in range(1,n):
        if n%d==0:
            bits|=bits<<d
    return bits

def main(path):
    fixed=3*7*31
    starter=fixed*5
    bits=sums_of_divisors(starter)
    total=bits.bit_length()-1
    assert total==2889 and all(bits>>y&1 for y in range(18,total-17))
    misses=[i for i in range(18) if not(bits>>i&1)]
    assert misses==[2,14,17] and all(b-a>1 for a,b in zip(misses,misses[1:]))
    # Every residue mod 5 has a small representative among full divisor sums of 651.
    digits=(0,1,7,3,4)
    assert all(d%5==i and sums_of_divisors(fixed)>>d&1 for i,d in enumerate(digits))
    assert sum(i for i in range(1,fixed+1) if fixed%i==0)==1024
    assert 5*18+max(digits)<=total-17 and 2*5*(total-18)>=5*total+1024
    certs=[dict(c['factors']) for c in json.loads(path.read_text())['certificates']]
    mers=small(60)
    for q,last in ((59,667867),(109,10078039)):
        seen=0;least=None
        def axes(t):
            thresholds=sorted({1}|{a[t] for a in certs if t in a})
            return list(zip(thresholds,[x-1 for x in thresholds[1:]]+[-1]))
        for (u,U),(v,V) in product(axes(5),axes(q)):
            for mask in range(1<<len(mers)):
                optional=[t for i,t in enumerate(mers) if mask>>i&1]
                base=prod(optional)*5**u*q**v
                if any(base%prod(t**e for t,e in c.items())==0 for c in certs):
                    continue
                I=prod(ratio(t,1) for t in optional)*ratio(5,U)*ratio(q,V)
                if I*F(2**60,2**60-2)*F(10001,10000)<=2:
                    continue
                seen+=1
                assert all(t in optional for t in (3,7,31))
                m=fixed*5**u*q**v
                S=1024*((5**(u+1)-1)//4)*((q**(v+1)-1)//(q-1))
                s=S-m
                assert (U==u and (5**(u+1)-1)//4%31==0) or (V==v and (q**(v+1)-1)//(q-1)%5==0)
                assert gcd(2*m,S)%10==0 or gcd(2*m,S)%62==0
                assert 2*last<=s-35
                least=s if least is None else min(s,least)
        assert F(total,starter)>F(8,15)+F(35,starter)
        assert 4*total>=starter+35
        print('large final base',q,'surviving boxes',seen,'least starting proper sum',least,'upper base',last)
    print('starter',starter,'missing low sums',misses,'residue representatives',list(digits))

if __name__=='__main__':
    main(Path(sys.argv[1]))

"""Certify a proposed divisibility cover by static, independent rational boxes."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import argparse
import json

def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

def bins(p, entries):
    # Divisibility by every submitted entry is constant on each exponent interval.
    ends = sorted({1} | {s.get(p,0) for s in entries if p in s})
    return list(zip(ends,[v-1 for v in ends[1:]]+[None]))

def upper_index(p,e):
    return F(p,p-1) if e is None else F(p**(e+1)-1,(p-1)*p**e)

def proof(rows, state):
    entries=[dict(row['factors']) for row in rows]
    cores=[int(row['n']) for row in rows]
    # The seven optional factors through length 19 cover every certificate.
    # Up to 31, trial primality certifies the optional lengths; longer exponents
    # can all be included in the upper bound, even allowing composite lengths.
    small=[(1<<j)-1 for j in range(2,20) if prime((1<<j)-1)]
    fixed_upper=F(1<<31,(1<<31)-1) # sum_{j=32}^infty 2^(-j)=2^-31
    for j in range(20,32):
        if prime((1<<j)-1):
            fixed_upper*=F(1<<j,(1<<j)-1)
    overall=fixed_upper*prod(F(q+1,q) for q in small)
    def without(p):
        return overall*(F(p,p+1) if p in small else 1)
    assert overall*F(5,4)<2 and without(3)*F(3,2)<2
    assert overall*F(11,10)**2<2
    root_count=covered=deficient=0
    skipped=max(overall*F(5,4),without(3)*F(3,2),overall*F(11,10)**2)
    closest=F(0)
    worst=None
    for p in (3,5,7):
        remote=without(p)*F(p,p-1)*F(257,256)
        assert remote<2
        skipped=max(skipped,remote)
        for q in range(p+2,257,2):
            if not prime(q): continue
            pair_bound=without(p)*(F(q,q+1) if q in small else 1)*upper_index(p,None)*upper_index(q,None)
            if pair_bound<=2:
                skipped=max(skipped,pair_bound)
                continue
            root_count+=1
            optional=[v for v in small if v not in (p,q)]
            for size in range(len(optional)+1):
                for choice in combinations(optional,size):
                    m=prod(choice)
                    factor=fixed_upper*prod(F(v+1,v) for v in choice)
                    for (a,A),(b,B) in product(bins(p,entries),bins(q,entries)):
                        lowest=m*p**a*q**b
                        if any(lowest%v==0 for v in cores):
                            covered+=1
                            continue
                        upper=factor*upper_index(p,A)*upper_index(q,B)
                        if upper>closest:
                            closest=upper;worst=(p,q,choice,(a,A),(b,B))
                        if upper>2:
                            raise ValueError(('uncovered box',worst if upper==closest else (p,q,choice,a,b), str(upper)))
                        deficient+=1
    assert skipped < closest < 2
    margin=2-closest
    ceiling=(2*margin.denominator+margin.numerator-1)//margin.numerator
    state.update(omitted_roots_max=str(skipped),largest_possible_third_base=ceiling-1, input_cores=len(cores),possible_pairs=root_count,covered_boxes=covered,
                 deficient_boxes=deficient,largest_uncovered_upper=str(closest),
                 closest_box=worst,margin_below_two=str(2-closest))
    return state

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    parser.add_argument('--drop',type=int)
    args=parser.parse_args()
    rows=json.loads(args.certificate.read_text())['certificates']
    if args.drop is not None:
        assert any(int(row['n'])==args.drop for row in rows)
        rows=[row for row in rows if int(row['n'])!=args.drop]
    print(json.dumps(proof(rows,{}),indent=2))

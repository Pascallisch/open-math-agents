"""Represent an entire interval of excesses via exact unions of integer intervals."""
from heapq import merge
from math import isqrt
from pathlib import Path
from runpy import run_path
model=run_path(str(Path(__file__).with_name('duet_tails.py')))

def digit_intervals(factors):
    weights=[1]
    for p,e in factors:
        weights=[u*p**a for u in weights for a in range(e+1)]
    weights.sort()
    intervals=[(0,0)]
    for d in weights:
        combined=merge(intervals,((l+d,r+d) for l,r in intervals))
        result=[]
        for l,r in combined:
            if result and l<=result[-1][1]+1:
                if r>result[-1][1]:
                    result[-1]=(result[-1][0],r)
            else:result.append((l,r))
        if len(result)>100000:raise ArithmeticError('interval limit')
        intervals=result
    return intervals


def holes(xs):
    return [(b+1,c-1) for (_,b),(c,_) in zip(xs,xs[1:])]


def ceil_ratio(n,d):return -((-n)//d)


def main():
    for p,a,r,b,h,s,lo,hi in model['rows']():
        factors=[(3,1),(5,1),(7,1),(11,1),(p,a),(r,b)]
        intervals=digit_intervals(factors)
        d=2*h-s
        assert d>0 and intervals[0][0]==0 and intervals[-1][1]==s
        fail=[]
        for x,y in holes(intervals):
            l=max(lo,ceil_ratio(s-y,d));u=min(hi,(s-x)//d)
            if u>=l:fail.append((l,u))
        qleft=0
        for l,u in fail:
            for q in range(l,u+1):
                if not model['prime'](q):continue
                qleft+=1
                excess=s-d*q
                # Singleton or three times the outside prime, then any full H subset.
                resolved=False
                for z in [1,3,5,7,11,15,21,33,35,55,77,105,165,231,385]:
                    if any(l1<=excess-z*q<=u1 for l1,u1 in intervals):
                        assert h>z and h%z==0
                        resolved=True
                        break
                assert resolved,('candidate requires another check',q,excess)
                print('mixed certificate',p,a,r,b,q,'weight in q-layer',z,flush=True)
        print('row',p,a,r,b,'full H intervals',len(intervals),'remaining q bands',fail,
              'prime exceptions solved',qleft,flush=True)


if __name__=='__main__':main()

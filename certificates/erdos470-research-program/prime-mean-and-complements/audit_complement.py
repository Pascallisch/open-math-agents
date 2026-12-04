"""Check the divisor-pair sieve output by inclusive intervals in the last prime variable."""
from heapq import merge
from math import isqrt
from pathlib import Path
import argparse


def weights(n):
    low=[]
    high=[]
    for d in range(1,isqrt(n)+1):
        if n%d:
            continue
        low.append(d)
        if n!=d*d:
            high.append(n//d)
    return low+high[::-1]


def joined(left,right):
    result=[]
    for lo,hi in merge(left,right):
        if result and lo<=result[-1][1]+1:
            result[-1]=(result[-1][0],max(result[-1][1],hi))
        else:
            result.append((lo,hi))
    return result


def audit(path):
    failures=[]
    rows=covered=all_choices=0
    for line in path.read_text().splitlines():
        h,s,ql,qu,q1,a1,e1=map(int,line.split())
        ds=weights(h)
        assert s==sum(ds)
        d=2*h-s
        assert d>0 and (q1,a1,e1)==(0,0,0)
        assert ql==max(3,(s//(d+1)+1)|1)
        top=(s-1)//d
        assert qu==top-(top%2==0)
        assert 0<s-d*qu<=s-d*ql<ql
        cap=s-d*ql
        sums=[(0,0)]
        for v in ds:
            if v>cap:
                break
            sums=joined(sums,((a+v,min(cap,b+v)) for a,b in sums if a+v<=cap))
        # Map each represented excess interval to odd q values in ascending order.
        # Retain only intersections with the original inclusive bounds.
        cursor=ql
        for a,b in reversed(sums):
            start=max(ql,(s-b+d-1)//d)|1
            end=min(qu,(s-a)//d)
            if not end%2:
                end-=1
            if end<start or end<cursor:
                continue
            for q in range(cursor,start,2):
                failures.append((h,q,s-d*q))
            covered+=(end-max(start,cursor))//2+1
            cursor=end+2
        for q in range(cursor,qu+1,2):
            failures.append((h,q,s-d*q))
        rows+=1
        all_choices+=(qu-ql)//2+1
    assert all_choices==covered+len(failures)
    assert all(h%q==0 or len(weights(q))!=2 for h,q,e in failures)
    print('Prefixes, odd singleton choices, represented choices:',rows,all_choices,covered)
    print('Remaining (complement, integer base, excess):',failures)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('paired_sieve',type=Path)
    audit(ap.parse_args().paired_sieve)

"""Enumerate attainable integer intervals directly, including at trillion-size axes."""
from heapq import merge
from math import isqrt
from sys import argv

def proper(h,p,e):
    n=h*p**e
    ds=set()
    for d in range(1,isqrt(h)+1):
        if h%d==0:ds.update((d,h//d))
    return sorted(d*p**j for d in ds for j in range(e+1) if d*p**j<n)

def direct(h,p,a):
    intervals=[(0,0)]
    weights=proper(h,p,a)
    length=0
    for w in weights:
        upcoming=[]
        for left,right in merge(intervals,((u+w,v+w) for u,v in intervals)):
            if upcoming and left<=upcoming[-1][1]+1:
                if right>upcoming[-1][1]:
                    upcoming[-1]=(upcoming[-1][0],right)
            else:upcoming.append((left,right))
        intervals=upcoming
        length+=w
    assert intervals[0][0]==0 and intervals[-1][1]==length
    gaps=[right[0]-left[1]-1 for left,right in zip(intervals,intervals[1:])]
    return sum(gaps),max(gaps,default=0),len(intervals)

if __name__=='__main__':
    for h,p,upper in ((87,5,9),(93,5,9),(174,23,5),(701569,163,6)):
        for a in range(0,upper+1):
            total,gap,segments=direct(h,p,a)
            if h==701569 and a>=3:assert (total,gap)==(105644,5119)
            if h==87 and a>=6:assert total==8*5**(a-1)+238
            if h==93 and a>=6:assert total==12*5**(a-1)+266
            if h==174 and a>=3:assert 11*total==42*23**a+3170
            print(h,p,a,total,gap,segments,flush=True)

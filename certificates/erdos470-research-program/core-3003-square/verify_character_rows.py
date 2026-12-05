"""Rebuild the small-prime restrictions directly from t^2+t+1 on each old interval."""
from array import array
from math import isqrt
import sys


def verify(name):
    with open(name) as f:
        n,k,scale,cut=map(int,f.readline().split())
        pool=list(map(int,f.readline().split()))
        assert len(set(pool))==len(pool)==n and sorted(pool)==pool
        ell_values = [p for p in range(3,1000) if p%3==1 and all(p%i for i in range(2,isqrt(p)+1))]
        prefix={}
        for ell in ell_values:
            hits=array('H',[0])
            values=array('H',[1])
            for t in pool:
                hits.append(hits[-1]+int((t*t+t+1)%ell==0))
                values.append(values[-1]*(t%ell)**2%ell)
            prefix[ell]=(hits,values)
        count=0
        for _ in range(k):
            lo,hi,left,right,size=map(int,f.readline().split())
            row=list(map(int,f.readline().split()))
            assert len(row)==2*size
            present=set()
            for ell,c in zip(row[::2],row[1::2]):
                hits,values=prefix[ell]
                assert ell not in present and hits[hi]>hits[lo]
                assert c*values[lo]%ell==22022*values[hi]%ell
                present.add(ell)
                count+=1
            assert present=={ell for ell,(h,_) in prefix.items() if h[hi]>h[lo]}
        assert not f.read().strip()
    print('Complete arithmetic restriction rows',count,'over all',k,'retained consecutive supports, direct trial divisions and prefix-square checks.')


if __name__=='__main__':
    verify(sys.argv[1])

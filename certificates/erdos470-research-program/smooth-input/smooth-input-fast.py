"""Use a sparse divisor search followed by an exact small-target witness."""
from bisect import bisect_right
from pathlib import Path
from importlib.machinery import SourceFileLoader
import sys

def solve(n,fs,E,ps):
    grids=[[] for _ in range(2)];sizes=[1,1]
    for p,P in zip(ps,fs):
        if P==1:continue
        pw=[1]
        while pw[-1]<P:pw.append(pw[-1]*p)
        j=int(sizes[1]<sizes[0])
        grids[j].append(pw);sizes[j]*=len(pw)
    if sizes[0]>sizes[1]:grids.reverse()
    A=[1]
    for line in grids[0]:A=[a*b for a in A for b in line]
    B=[1]
    for line in grids[1]:B=[a*b for a in B for b in line]
    B.sort();A.sort()
    Ashort=A[:8]+A[::max(1,len(A)//10)]
    for cap,keep,use in ((2048,320,Ashort),(10000,2500,Ashort),(25000,1000,A),(25000,5000,A),(25000,15000,A)):
        T=E;lim=n-1;out=[]
        while T>cap:
            hi=min(lim,T-keep);d=0
            for a in use:
                if a>hi:continue
                i=bisect_right(B,hi//a)-1
                if i>=0:d=max(d,a*B[i])
            if d==0:break
            T-=d;lim=d-1;out.append(d)
        if T>cap:continue
        coins=sorted(a*b for a in A for b in B[:bisect_right(B,min(lim,T)//a)])
        rr=[1];mask=(1<<(T+1))-1
        for i,c in enumerate(coins):
            rr.append((rr[-1]|(rr[-1]<<c))&mask)
            if rr[-1]>>T:
                for j in range(i,-1,-1):
                    if not (rr[j]>>T)&1:out.append(coins[j]);T-=coins[j]
                assert not T and sum(out)==E and len(out)==len(set(out)) and all(n%d==0 and d<n for d in out)
                return out
    return None

if __name__=='__main__':
    base=SourceFileLoader('smooth_input',str(Path(__file__).with_name('smooth-input.py'))).load_module()
    base.run(int(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else None,solver=solve)

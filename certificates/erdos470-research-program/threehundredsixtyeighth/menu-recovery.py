"""Exact integers only. Test both terminal cases at all prefix heights."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else here/'prime-menus.tsv'
C=(315,1155,815634435)
H5=tuple(product(range(1,6),repeat=3))

def possible(lo_num,lo_den,hi_num,hi_den,minimum,odd):
    n=max(minimum,-(-lo_num//lo_den))
    n+=(odd-n)%2
    return n if n*hi_den<=hi_num else None

def lanes(p):
    power=1
    sig=1
    vals=[]
    for h in range(1,6):
        power*=p
        sig+=power
        vals.append((power,sig,p-1 if h==5 else power,p if h==5 else sig))
    return vals

counts=Counter()
survivors=[]
last=(0,0,0,0,0)
for line in source.read_text().splitlines():
    A,k,p,q,r=map(int,line.split())
    this=(A,k,p,q,r)
    assert this>last
    last=this
    E=2*A+k
    H=E//2
    assert A in C and k>=180 and k%12==0 and (3*k+5*A)*k<A*A
    assert p<q<r and {s-A-k for s in (p,q,r)} <= {-2,2,4,8}
    rs=[p,q,r]
    maps=[lanes(s) for s in rs]
    counts[A]+=1
    for h in H5:
        x,y,z=(d[j-1] for d,j in zip(maps,h))
        L=A*x[0]*y[0]*z[0]
        D=L-(A-3)*x[1]*y[1]*z[1]
        U=A*x[2]*y[2]*z[2]
        V=U-(A-3)*x[3]*y[3]*z[3]
        assert 0<D<L and 0<V<U and H<L
        if 5 in h:
            n=possible(L-H,D,U,V,E+2,0)
        else:
            n=possible(L-H,D,L-H,D,E+2,0)
        if n is not None:
            survivors.append((this,h,'single',n))
        n=possible(L*L-D*D-H*D,L*D,U,V,E+1,1)
        if n is not None:
            survivors.append((this,h,'repeat',n))
for A in C:
    print(A,'prime triples',counts[A],'prefix boxes',125*counts[A],'terminal intervals',250*counts[A])
for row in survivors: print('UNSETTLED interval only',row)
print('unsettled',len(survivors))
assert not survivors

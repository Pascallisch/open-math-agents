"""Verify high-range masks at the strengthened threshold, and a near-sharp deficient control."""
from itertools import product
from math import prod
from fractions import Fraction as F
from pathlib import Path
import sys,json
from proximity import EPS,binary_lengths,index,prime

def check(path):
    certs=[dict(c['factors']) for c in json.loads(path.read_text())['certificates']]
    seeds=tuple(2**j-1 for j in binary_lengths() if j<=60)
    def intervals(p):
        low=sorted({1}|{c[p] for c in certs if p in c})
        return list(zip(low,[v-1 for v in low[1:]]+[0]))
    for q in (59,109):
        count=0
        for (u,U),(v,V) in product(intervals(5),intervals(q)):
            for mask in range(1<<len(seeds)):
                optional=[p for i,p in enumerate(seeds) if mask>>i&1]
                base=5**u*q**v*prod(optional)
                if any(base%prod(p**e for p,e in c.items())==0 for c in certs):
                    continue
                upper=index(5,U)*index(q,V)*prod(index(p,1) for p in optional)*F(2**60,2**60-2)*F(10001,10000)
                if upper<2-EPS:
                    continue
                count+=1
                assert {3,7,31}<=set(optional)
                if q==59:
                    assert U==u and u in (2,5) and v>=2
                else:
                    assert (U==u==5) or (u>=6 and v==V==1)
        print('upper-bound projections',q,'cases left',count)
    # A deficient integer is an upper bound on the best uniform positive gap.
    lengths=(2,3,5,7,13,17,61,89,107)
    assert set(lengths)<=set(binary_lengths()) and prime(10030973)
    factors={2**j-1:1 for j in lengths}
    factors.update({5:5,109:1,10030973:3})
    n=prod(p**e for p,e in factors.items())
    s=prod((p**(e+1)-1)//(p-1) for p,e in factors.items())
    assert sum(((p**(e+1)-1)//(p-1)).bit_count()>1 for p,e in factors.items())==3
    d=F(2*n-s,n)
    assert EPS<d<F(174243892452,10**24)
    print('actual deficient number',n,'sigma',s,'exact gap',d)
    print('fourth base ceiling',(2/EPS).__ceil__()-1)

if __name__=='__main__':
    check(Path(sys.argv[1]))

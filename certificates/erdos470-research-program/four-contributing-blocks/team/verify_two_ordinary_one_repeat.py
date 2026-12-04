"""Independent Cartesian replay for all 518 two-ordinary, one-repeat cells."""
from itertools import product
from fractions import Fraction
from math import isqrt,prod
from pathlib import Path
import json

def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

def verify(path):
    data=json.loads(path.read_text())
    m,p=data['m'],data['p']
    records={}
    for cert in data['certificates']:
        factors=cert['factors']
        assert all(prime(q) and e>=1 for q,e in factors)
        n=prod(q**e for q,e in factors)
        S=prod(sum(q**i for i in range(e+1)) for q,e in factors)
        ds=list(map(int,cert['witness']))
        assert n==int(cert['n']) and S-2*n==int(cert['excess'])>0
        assert len(ds)==len(set(ds)) and all(0<t<n and n%t==0 for t in ds)
        assert sum(ds) in (n,S-2*n)
        records[n]=dict(factors)
    assert not data['unproved']
    assert [r[0] for r in data['roots']]==[q for q in range(p+1,data['q_cap']+1) if prime(q) and q&(q+1)]
    total=0;worst=Fraction(0)
    for q,J,_,max_index in data['roots']:
        # Composite prime-index Mersenne numbers under 2^30 have easy explicit factors.
        assert J<=30
        mers=[]
        for j in range(2,J+1):
            if not prime(j):continue
            Q=2**j-1
            if prime(Q):mers.append(Q)
        bases=sorted(set([m,p,q,*mers]))
        rows=[]
        for f in records.values():
            if all(v in bases for v in f) and all(e<=1 for v,e in f.items() if v not in (p,q,m)):
                rows.append(tuple(f.get(v,0) for v in bases))
        axes=[];masks=[];ratios=[]
        for i,v in enumerate(bases):
            if v in (p,q,m):
                caps=sorted({a[i]-1 for a in rows if a[i]})+[None]
            else:caps=[0,1]
            axes.append(range(len(caps)))
            masks.append([sum(1<<z for z,a in enumerate(rows) if e is None or a[i]<=e) for e in caps])
            ratios.append([Fraction(v,v-1) if e is None else Fraction(sum(v**j for j in range(e+1)),v**e) for e in caps])
        best=Fraction(0)
        def visit(axis,mask,num,den):
            nonlocal best
            if axis==len(axes):
                if mask==0 and num*best.denominator>den*best.numerator:
                    best=Fraction(num,den)
                return
            for i,R in enumerate(ratios[axis]):
                visit(axis+1,mask&masks[axis][i],num*R.numerator,den*R.denominator)
        visit(0,(1<<len(rows))-1,1,1)
        assert best==Fraction(max_index) and best*Fraction(2**J,2**J-2)<2
        total+=prod(map(len,axes))
        worst=max(worst,best*Fraction(2**J,2**J-2))
    print('verified',m,p,'roots',len(data['roots']),'integer witnesses',len(records),'static cells',total,'worst total index',str(worst),flush=True)
    return set(records),total

if __name__=='__main__':
    all_n=set();cells=0
    for p in sorted(Path(__file__).parent.glob('two-ordinary-m*-p*.json')):
        ns,c=verify(p);all_n|=ns;cells+=c
    print('distinct exact divisor witnesses',len(all_n),'static cells',cells)

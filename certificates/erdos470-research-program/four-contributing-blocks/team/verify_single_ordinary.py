"""Read numerical divisor witnesses and exhaust independent static exponent cells."""
from fractions import Fraction
from itertools import product
from math import prod, isqrt
from pathlib import Path
import json


def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))


def check(p):
    data=json.loads(Path(__file__).with_name('single-ordinary-'+str(p)+'.json').read_text())
    cutoff=data['cutoff']
    composites={11:23,23:47,29:233,37:223,41:13367,43:431,47:2351,53:6361,59:179951}
    bases=[p]
    for j in range(2,cutoff+1):
        if not prime(j):continue
        q=2**j-1
        if j in composites:
            assert 1<composites[j]<q and q%composites[j]==0
        else:
            assert prime(q)
            bases.append(q)
    bases.sort()
    assert bases==data['primes']
    threshold=Fraction(2**cutoff,2**cutoff-2)
    assert threshold<Fraction(data['tail_upper'])
    patterns=[]
    for row in data['certificates']:
        es=row['exponents']
        n=prod(q**e for q,e in zip(bases,es))
        S=prod(sum(q**j for j in range(e+1)) for q,e in zip(bases,es))
        excess=S-2*n
        assert n==int(row['n']) and excess==int(row['excess']) and excess>0
        witness=list(map(int,row['summands']))
        assert len(witness)==len(set(witness)) and all(0<d<n and n%d==0 for d in witness)
        assert sum(witness) in (excess,n)
        assert all(e==0 or S//sum(q**j for j in range(e+1))*sum(q**j for j in range(e)) <= 2*(n//q) for q,e in zip(bases,es))
        patterns.append(es)
    caps=[sorted({es[i]-1 for es in patterns if es[i]})+[None] for i in range(len(bases))]
    index=[]
    for q,opts in zip(bases,caps):
        index.append([Fraction(q,q-1) if e is None else Fraction(sum(q**j for j in range(e+1)),q**e) for e in opts])
    forbidden=[tuple(sum(e is not None and e<e0 for e in opts) for opts,e0 in zip(caps,es)) for es in patterns]
    # An actual exponent is mapped to the first cap at least as large (or infinity);
    # since every witness exponent produces a boundary immediately before it,
    # witness containment is constant throughout each cell.
    best=Fraction(0);free=0
    for cell in product(*(range(len(x)) for x in caps)):
        if any(all(i>=j for i,j in zip(cell,cut)) for cut in forbidden):continue
        free+=1
        cap=prod(arr[i] for arr,i in zip(index,cell))
        if cap>best:best=cap
    assert best==Fraction(data['nearest_deficient'])
    assert best*threshold<2
    print('ordinary',p,'certificates',len(patterns),'static cells',prod(map(len,caps)),'avoiding',free,
          'maximum core index',best,'smallest certified total gap',2-best*Fraction(data['tail_upper']),
          'largest certified N',max(int(r['n']) for r in data['certificates']))


if __name__=='__main__':
    raw=prod(Fraction(q,q-1) for q in (3,7,31,127))*Fraction(4095,4093)
    assert raw*Fraction(13,12)==Fraction(4657471,2357568)<2
    print('all Mersenne saturation times 13/12 below',raw*Fraction(13,12))
    for p in (5,11):check(p)

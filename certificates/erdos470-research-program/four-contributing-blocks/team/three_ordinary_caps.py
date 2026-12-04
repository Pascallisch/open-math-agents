"""Exact third-prime bound from known 2-contributor certificates, per ordinary pair."""
from fractions import Fraction as F
from math import prod,isqrt
from itertools import product
import json
from pathlib import Path

def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))

def run():
    root=Path(__file__).resolve().parent
    certs=json.loads((root.parents[1]/'fifty-divisors'/'mersenne-all-excess.json').read_text())['certificates']
    ms=(3,7,31,127,8191,131071,524287,2147483647)
    tail=F(2**60,2**60-2)
    rows=[]
    for p,q_max in ((5,234),(11,15)):
        for q in range(p+2,q_max+1,2):
            if not prime(q) or q&(q+1)==0:continue
            bases=sorted([*ms,p,q])
            masks=[]
            for cert in certs:
                factors=dict(cert['factors'])
                if all(t in bases for t in factors) and all(factors.get(t,0)<=1 for t in ms):
                    masks.append([factors.get(t,0) for t in bases])
            caps=[]
            for i,t in enumerate(bases):
                if t in ms:caps.append([0,1])
                else:caps.append(sorted({v[i]-1 for v in masks if v[i]})+[None])
            ratios=[[F(t,t-1) if e is None else F(t**(e+1)-1,(t-1)*t**e) for e in v] for t,v in zip(bases,caps)]
            maskset=[tuple(sum(e is not None and e<m for e in opts) for opts,m in zip(caps,w)) for w in masks]
            best=F(0);bestrow=None
            for idx in product(*(range(len(opts)) for opts in caps)):
                if any(all(i>=j for i,j in zip(idx,cut)) for cut in maskset):continue
                val=prod(arr[i] for arr,i in zip(ratios,idx))
                if val>best:best=val;bestrow=tuple(a[i] for a,i in zip(caps,idx))
            best*=tail
            assert best<2
            bound=2/(2-best)
            # strict bound r<bound
            last=(bound.numerator-1)//bound.denominator
            if last>q:rows.append({'p':p,'q':q,'r_cap':last,'index':str(best),'exponents':bestrow})
    (root/'three-ordinary-caps.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(len(rows),'roots; 12 widest',[(r['p'],r['q'],r['r_cap']) for r in sorted(rows,key=lambda t:-t['r_cap'])[:12]],flush=True)

if __name__=='__main__':run()

"""Verify external pair counts and replay the twelve largest-q cells for each first prime."""
import csv
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from sympy import prevprime
root=Path(__file__).resolve().parent
rows=[{k:int(v) for k,v in row.items()} for row in csv.DictReader((root/'pair-counts.csv').open())]
for lower, upper, size, total in [(105667,116999,594,444931380),(117000,119983,157,13050850),
                                  (120000,169991,2570,101480089),(105667,169991,3321,559462319)]:
    subset=[r for r in rows if lower<=r['p']<=upper]
    assert (len(subset),sum(r['admissible_pairs'] for r in subset))==(size,total)
    digest=sha256(''.join(f"{r['p']},{r['admissible_pairs']}\n" for r in subset).encode()).hexdigest()
    if size==594:
        assert digest=='03f473e5b78f1bb2de941f694532131860d480f2748eed36212fef363c40e06b'
        assert sum(r['prime_pairs'] for r in subset)==728023193
    print(lower,upper,size,total,digest)
cells=trials=hits=0
for row in rows:
    p=row['p']
    h=16588800*(p+1)
    c=16588957*p
    q=row['upper_inclusive']+1
    done=0
    while done<12:
        q=int(prevprime(q))
        assert q>row['lower_exclusive']
        b=h*(q+1)
        if gcd(c*q,b)!=1:continue
        d=c*q-b
        assert d>0
        # s=(b(r+1)-1)/(dr-b); strict r<s bounds r via the positive root.
        lower=max(q+1,b//d+1)
        upper=(b+isqrt(b*b+d*(b-1)-1))//d
        for r in range(lower+(lower%2==0),upper+1,2):
            trials+=1
            s,rem=divmod(b*(r+1)-1,d*r-b)
            if rem==0 and s>r and s%2==1:
                assert h*(q+1)*(r+1)*(s+1)-c*q*r*s==1
                hits+=1; print('HIT',p,q,r,s,flush=True)
        done+=1
        cells+=1
print('Direct last-twelve-q replay:',cells,'cells;',trials,'odd r trials;',hits,'ordered odd completions')

"""Apply both published two-fresh-prime-power methods to the coprime extremal 31 core."""
from collections import Counter
from json import dumps
from math import prod
from pathlib import Path
from runpy import run_path
from sympy import primerange
import sys
here=Path(__file__).resolve().parent
root=here
SPECS=((3,7),(7,3),(13,4),(19,3))
h=prod(p**a for p,a in SPECS)
s=prod(sum(p**i for i in range(a+1)) for p,a in SPECS)
d=2*h-s
assert 2*h*123095759==d*146952546135759
cap=(4*h-1)//d
stats=Counter();mode=sys.argv[1];hits=[]
if mode=='first':
    code=run_path(str(root/'solve.py'))
    primes=code['sieve'](cap)
    values=code['scan_core'](h,s,47,(2,),primes,stats)
    for p,e,q,Q,E in values:
        hits.append((p,e,q,Q,E))
elif mode=='second':
    code=run_path(str(root/'verify.py'))
    for p in primerange(48,cap+1):
        if s*(p+1)>=2*h*p or s*p*p<=2*h*(p-1)**2: continue
        if s%p==0:continue
        for P,q,Q,E in code['all_last'](h,s,p,(2,),stats):
            if h%q and P%q and not code['is_provably_composite'](q):
                hits.append((P,q,Q,E))
else: raise SystemExit('use first or second')
result=dict(method=mode,body=h,sigma=s,prime_ceiling=cap,stats=stats,possible=hits)
if hits:
    (here/('ALERT-pair-'+mode+'.json')).write_text(dumps(result)+'\n')
print(dumps(result))

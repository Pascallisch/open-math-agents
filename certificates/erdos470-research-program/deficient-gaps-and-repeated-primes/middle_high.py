"""Complete the high exponents of the middle exterior prime."""
from math import gcd
from pathlib import Path
from runpy import run_path
from sympy import isprime, primerange
import json
H=146952546135759
S=293904846080000
r0=1205287
R=3600000
assert r0**7>2+2*H*R*S*(R+1)
counts={b:[0,0] for b in (5,6,7)}
for r in primerange(r0,R):
    h,s=H*r,S*(r+1)
    if gcd(h,s)>1 or s*r*r<=2*h*(r-1)**2:
        continue
    d=2*h-s
    low=max(r+1,2*h//d+1)
    for b in counts:
        topK=2*h*s//(low**(b-1)-2)
        high=min((2*h+topK)//d,(2*h+s)//d)
        if high<low:
            continue
        counts[b][0]+=1
        for p in range(low+(low%2==0),high+1,2):
            counts[b][1]+=1
            v=p**b
            sp=s*((p*v-1)//(p-1))
            delta=2*h*v-sp
            if delta<=0:
                continue
            q,rem=divmod(sp-2,delta)
            if rem==0 and r<p<q and isprime(p) and isprime(q):
                hit=[r,p,b,q]
                Path(__file__).with_name('ALERT-middle-primary.json').write_text(json.dumps(hit))
                raise RuntimeError(hit)
print(json.dumps({'rows_and_odd_bases':counts,'hits':0}))

"""Complete search on the fixed 31-smooth body with two larger singleton primes."""
from fractions import Fraction
from math import gcd
from pathlib import Path
from runpy import run_path
import json
from sympy import primerange

prior=Path(__file__).resolve().parents[1]/'three-prime-and-quartic'
pair_search=run_path(str(prior/'product_search.py'))['pair_search']
h0=3**7 * 7**3 * 13**4 * 19**3
s0=293904846080000
r0=1205287
stop=3600000
assert s0*stop**3 < 2*h0*(stop-1)**3
lim=(2*h0-s0)*r0-2*h0
assert lim>0
pmax=2*s0*r0//lim+2
qmax=s0*stop*(pmax+1)
powercap=s0*(pmax+1)*(qmax+1)+2*stop
assert r0**9>powercap and r0**9>s0*(pmax+1)
counts={a:[0,0,0] for a in range(2,9)}
for r in primerange(r0,stop):
    v=r
    for a in range(2,9):
        v*=r
        s=s0*((v*r-1)//(r-1))
        h=h0*v
        if gcd(s,h)>1 or s*(r+1)**2<=2*h*r*r:
            continue
        hits,(trial,residue)=pair_search(h,s,2,r)
        if hits:
            out={'core':h0,'r':r,'a':a,'terminals':hits}
            Path(__file__).with_name('ALERT-primary.json').write_text(json.dumps(out))
            raise RuntimeError(out)
        data=counts[a]
        data[0]+=1;data[1]+=trial;data[2]+=residue
print(json.dumps({'initial_prime_lower':r0,'prime_stop':stop,'upper_p':pmax,'exponent_cap':8,'counts_prefixes_trials_products':counts,'hits':0}))

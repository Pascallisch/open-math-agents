"""Independent saturation/monotonic interval plus full Euler-factor audit."""
from pathlib import Path
from math import gcd,prod
from runpy import run_path
import json
from sympy import isprime
H=3**7*7**3*13**4*19**3
S=prod((p**(1+e)-1)//(p-1) for p,e in [(3,7),(7,3),(13,4),(19,3)])
prime=run_path(str(Path(__file__).resolve().parents[1]/'three-prime-and-quartic'/'sum_search.py'))['sieve'](3600000)
counters={b:[0,0] for b in (5,6,7)}
for r in range(1205258,len(prime),1):
    if not prime[r] or S*r**3<=2*H*(r-1)**3: continue
    h,s=H*r,S*(1+r)
    if gcd(h,s//2)>1:continue
    d=2*h-s
    for b,c in counters.items():
        first=max(r+1,2*h//d+1)
        def possible(p):
            # q > (p^b-2p)/(2h) and q < sp/(dp-2h).
            return (p**b-2*p)*(d*p-2*h) < 2*h*s*p
        if not possible(first):continue
        a=first; z=max(first+1,2*first)
        while possible(z):z*=2
        while a+1<z:
            mid=(a+z)//2
            if possible(mid):a=mid
            else:z=mid
        for p in range(first,z):
            c[0]+=1
            v=p**b
            full=sum(p**j for j in range(b+1))
            den=2*h*v-s*full
            num=s*full-2
            if den<=0 or num%den:continue
            q=num//den
            if q<=p:continue
            c[1]+=1
            if isprime(p) and isprime(q):
                hit=[r,p,b,q];Path(__file__).with_name('ALERT-middle-audit.json').write_text(json.dumps(hit))
                raise RuntimeError(hit)
print(json.dumps({'integer_bases_and_pairs':counters,'hits':0}))

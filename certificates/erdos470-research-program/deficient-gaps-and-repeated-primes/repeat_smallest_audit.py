"""Full independent sum-residue replay, including every odd integer terminal pair."""
from math import gcd
from pathlib import Path
from runpy import run_path
import json
from sympy import isprime

base=Path(__file__).resolve().parents[1]/'three-prime-and-quartic'
audit=run_path(str(base/'sum_search.py'))
pair,sieve=audit['audit_pair'],audit['sieve']
powers={3:7,7:3,13:4,19:3}
from math import prod
H=prod(n**e for n,e in powers.items())
S=prod(sum(n**i for i in range(e+1)) for n,e in powers.items())
# Independently derive the first impossible r for a saturated upper bound.
rmin=1205258
upper=4000000
while (upper-rmin)>1:
    mid=(rmin+upper)//2
    if S*mid**3<2*H*(mid-1)**3: upper=mid
    else:rmin=mid
primes=sieve(upper)
start=next(r for r in range(1205258,upper) if primes[r])
# Use looser integer estimates for the exponent truncation.
P=260000000
assert S*start*2 < (P-1)*((2*H-S)*start-2*H)
Q=4_000_000*S*(P+1)
assert S*(P+1)*(Q+1)+8000000<start**9
for a in range(2,9):
    seen=small=sums=integral=0
    for r in range(start,upper):
        if not primes[r]:
            continue
        v=r**a
        h=H*v
        s=S*sum(r**k for k in range(a+1))
        if gcd(h,s//2)!=1:
            continue
        seen+=1
        o,t,u=pair(h,s,2,r)
        small+=t;sums+=u
        for p,q in o:
            integral+=1
            if isprime(p) and isprime(q):
                data=[H,r,a,p,q]
                Path(__file__).with_name('ALERT-sum.json').write_text(json.dumps(data))
                raise RuntimeError(data)
    print(a,upper,seen,small,sums,integral,'zero prime completions',flush=True)

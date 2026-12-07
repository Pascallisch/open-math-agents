"""Independent run in the target divisor sum s, with GNU factor and independent deterministic checks of its prime factors."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
import subprocess

LIMIT = 10**18
small = bytearray([1]) * 800001
small[:2] = bytes(2)
for i in range(2, isqrt(len(small)-1)+1):
    if small[i]:
        small[i*i::i] = bytes((len(small)-1-i*i)//i+1)

@lru_cache(None)
def prime(n):
    if n < len(small):
        return bool(small[n])
    # Extended to the full residual by deterministic Miller-Rabin at this smaller bound.
    assert n < 341550071728321 and n % 2
    d, k = n-1, 0
    while d % 2 == 0:
        d //= 2
        k += 1
    for base in (2,3,5,7,11,13,17):
        x = pow(base,d,n)
        if x in (1,n-1):
            continue
        for _ in range(k-1):
            x = x*x % n
            if x == n-1:
                break
        else:
            return False
    return True

def verify(rows):
    run = subprocess.run(['factor'],input=''.join(str(v)+'\n' for v,_ in rows),
                         text=True,capture_output=True,check=True)
    lines=run.stdout.splitlines()
    assert len(lines)==len(rows)
    counts = Counter()
    for (v,s), line in zip(rows,lines):
        key, values = line.split(':')
        fs = list(map(int, values.split()))
        assert int(key)==v and prod(fs)==v and all(map(prime,fs))
        actual = prod((p**(height+1)-1)//(p-1) for p,height in Counter(fs).items())
        counts['above' if actual>s else 'below' if actual<s else 'equal']+=1
    return counts

u=1
while 105*u*13 <= LIMIT:
    u*=13
    F=(13*u-1)//12
    if gcd(F,105)!=1:
        continue
    # Solve 32 F s + 3 = 35 u v for the unknown s up to its exact upper limit.
    coef, modulus = 32*F,35*u
    common=gcd(coef,modulus)
    if 3 % common:
        continue
    step=modulus//common
    first=(-3//common*pow(coef//common,-1,step)) % step or step
    vmax=LIMIT//(105*u)
    smax=(35*u*vmax-3)//coef
    if first>smax:
        continue
    rows=[]
    counts=Counter()
    total=0
    for s in range(first,smax+1,step):
        v,rem=divmod(coef*s+3,35*u)
        assert rem==0 and 0<v<=vmax
        if gcd(v,1365)!=1:
            continue
        total+=1
        rows.append((v,s))
        if len(rows)==2500:
            counts+=verify(rows)
            rows.clear()
    if rows:
        counts+=verify(rows)
    assert counts['equal']==0
    print('unitary 13-power',u,'eligible',total,'actual above',counts['above'],'below',counts['below'],'equal',counts['equal'])

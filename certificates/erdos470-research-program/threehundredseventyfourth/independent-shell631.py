"""Independent support census by integer endpoint inversion and a sieve."""
from bisect import bisect_left,bisect_right
import hashlib
from math import isqrt
from pathlib import Path
pmax=1533
sieve=bytearray([1])*(pmax+1)
sieve[0:2]=b'\0\0'
for p in range(2,isqrt(pmax)+1):
    if sieve[p]:
        for q in range(p*p,pmax+1,p): sieve[q]=0
primes=[p for p in range(943,pmax+1) if sieve[p]]
rows=0; upper=0; digest=hashlib.sha256()
def visit(pref, j, n, d):
    global rows,upper
    if len(pref)==4:
        z=105*d-104*n
        # Strict upper-index crossing imposes (105d−104n)p < 105d.
        b=len(primes) if z<=0 else bisect_right(primes,(105*d-1)//z)
        if b<=j: return
        upper+=b-j
        z=10500104*d-10400000*n
        if z<=0: return
        # Shell upper cap imposes (10500104d−10400000n)p >= 10500104d.
        a=max(j,bisect_left(primes,(10500104*d+z-1)//z))
        for p in primes[a:b]:
            rows+=1
            digest.update((' '.join(map(str,pref+(p,)))+' \n').encode())
        return
    for k in range(j,len(primes)-4+len(pref)):
        q=primes[k]
        visit(pref+(q,),k+1,n*q,d*(q-1))
visit((),0,317*631,316*630)
f=Path(__file__).with_name('631-shell.tsv')
assert digest.hexdigest()==hashlib.sha256(f.read_bytes()).hexdigest()
print(f'sieve={len(primes)} upper_pass={upper} shell_rows={rows} sha256={digest.hexdigest()}')

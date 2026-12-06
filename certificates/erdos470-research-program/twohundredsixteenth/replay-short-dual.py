"""Independent GNU factor with checked factors and deterministic primality."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt, prod
import subprocess


@lru_cache(None)
def split(n):
    line=subprocess.check_output(['factor',str(n)],text=True,timeout=25).strip()
    h, body=line.split(':')
    fs=tuple(map(int,body.split()))
    assert int(h)==n and all(q>1 for q in fs) and prod(fs)==n
    return fs


@lru_cache(None)
def prime(n):
    if n==2: return True
    if n<2 or n%2==0: return False
    if n<2**64:
        # Complete deterministic Miller-Rabin witness set on n < 2^64.
        a=n-1
        while a%2==0: a//=2
        for b in (2,325,9375,28178,450775,9780504,1795265022):
            if b%n==0: continue
            x=pow(b,a,n);j=a
            while x not in (1,n-1) and 2*j<n-1:
                x=x*x%n;j*=2
            if x!=n-1 and not (j==a and x==1):return False
        return True
    qs=set(split(n-1))
    assert all(prime(q) for q in qs)
    for q in qs:
        if not any(pow(b,n-1,n)==1 and gcd(pow(b,(n-1)//q,n)-1,n)==1
                   for b in range(2,1000)):
            return False
    return True


out=defaultdict(list)
counts=Counter()
for m in (3,5,7):
    for p in range(3,15992,2):
        if not all(p%d for d in range(3,isqrt(p)+1,2)): continue
        value=sum(p**j for j in range(m))
        fs=Counter(split(value))
        assert all(prime(q) for q in fs),(m,p,fs)
        if len(fs)!=2 or any(q<=313 or q%(2*m)!=1 for q in fs):continue
        q,r=sorted(fs)
        out[q,r].append((p,m,fs[q],fs[r]));counts[m]+=1
    print(m,counts[m],flush=True)
assert tuple(counts[m] for m in (3,5,7))==(92,229,338)
assert all(len(ls)==1 and ls[0][2:]==(1,1) for ls in out.values())
print('659 distinct output pairs; 0 paired repetitions; 0 squared outputs')

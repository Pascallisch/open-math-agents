"""Exact inverse for two singleton primes plus physical repairs valid at any normalizer."""
from collections import Counter
from math import gcd, isqrt, prod
import subprocess

LIMIT=200000
sieve=bytearray([1])*(2*LIMIT+1)
sieve[:2]=bytes(2)
for j in range(2,isqrt(2*LIMIT)+1):
    if sieve[j]:
        sieve[j*j::j]=bytes((2*LIMIT-j*j)//j+1)
def factor_rows(nums):
    lines=subprocess.run(['factor'],input=''.join(str(v)+'\n' for v in nums),capture_output=True,text=True,check=True).stdout.splitlines()
    assert len(nums)==len(lines)
    for n,line in zip(nums,lines):
        key,parts=line.split(':')
        ps=list(map(int,parts.split()))
        assert int(key)==n and prod(ps)==n
        # Exact primality of each output factor, by a deterministic 64-bit test.
        assert all(prime_test(p) for p in ps)
        yield Counter(ps)

def prime_test(n):
    if n<len(sieve): return bool(sieve[n])
    assert n<341550071728321 and n%2
    d=n-1
    k=0
    while d%2==0:
        d//=2
        k+=1
    for a in (2,3,5,7,11,13,17):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(k-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True

def divs(factors):
    ds=[1]
    for p,h in factors.items():
        ds=[n*p**j for n in ds for j in range(h+1)]
    return sorted(ds)

def repair(a,p,q):
    fa=next(factor_rows([a]))
    fk=Counter({z:1 for z,f in fa.items() if f%2})
    common=gcd(prod(fk),p+q)
    if common>1:
        assert 2<=(p+q)//common<=a-1
        return 0,common
    for k in divs(fk):
        targets=[z-2*k for z in (p,q)]
        need=max(targets)
        if need<0: continue
        cm=next(factor_rows([k])) if k>1 else Counter()
        bits=1
        mask=(1<<(need+1))-1
        for coin in divs(fa+cm):
            if coin>=a*k or coin>need: break
            bits|=(bits<<coin)&mask
        for i,x in enumerate(targets):
            if x>=0 and (bits>>x)&1: return k,(p,q)[i]
    return None

bases=[i for i in range(13,LIMIT+1,2) if sieve[i]]
rows=[6*i*i+3*i-1 for i in bases]
failed=[]
formal=set()
counts=Counter()
by=Counter()
for p,ff in zip(bases,factor_rows(rows)):
    for b in divs(ff):
        if b%2==0: continue
        q=(b-2*p-1)//2
        # Only R378 escaped pairs need repair. They have p<q<2a<2p.
        if not p<q<2*p or not sieve[q]: continue
        a,rem=divmod(3*p*q+3*p+3*q+2,b)
        if rem or a%12 not in (7,11) or not (a>=11 and a+2<=p<q<2*a-3) or gcd(a,p*q)!=1: continue
        counts['formal']+=1
        formal.add((a,p,q))
        z=repair(a,p,q)
        if z: counts['repaired']+=1;by[z[0]]+=1
        else: failed.append((a,p,q))
print('smaller-prime cap',LIMIT,'primes',len(bases),'formal',counts['formal'],'repaired',counts['repaired'],'unresolved',len(failed))
print('successful k distribution',sorted(by.items()))
print('unresolved triples',failed)
reverse=set()
upper_bases=[n for n in range(13,2*LIMIT,2) if sieve[n]]
for q, ff in zip(upper_bases,factor_rows([6*q*q+3*q-1 for q in upper_bases])):
    for length in divs(ff):
        if length%2==0: continue
        p=(length-1)//2-q
        if not (13<=p<=LIMIT and p<q<2*p and sieve[p]): continue
        # Recover core from the divisor-sum threshold, independently of division by length.
        a=3*(p+1)*(q+1)//(2*(p+q+1))+1
        if (2*a-3)*(p+1)*(q+1)-2*a*p*q!=a-1: continue
        if a%12 in (7,11) and a>=11 and a+2<=p and q<2*a-3 and gcd(a,p*q)==1:
            reverse.add((a,p,q))
assert formal==reverse
print('reverse construction matched all',len(reverse),'formal triples')

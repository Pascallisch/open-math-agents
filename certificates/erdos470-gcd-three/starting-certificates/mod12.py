"""Claude Duet, E470-C1. For c = 1155*p (p prime, 13 <= p < PMAX), list the E = 6 (mod 12) in [0, sigma(c)]
that are not sums of distinct divisors of c, other than the forced middle window (s(c), c) when c is deficient.
usage: python3 -I mod12.py PMAX"""
import sys
import numpy as np
PMAX=int(sys.argv[1])
sieve=np.ones(PMAX,bool); sieve[:2]=False
for i in range(2,int(PMAX**.5)+1):
    if sieve[i]: sieve[i*i::i]=False
base=[1,3,5,7,11,15,21,33,35,55,77,105,165,231,385,1155]
extra=0; first=None; tested=0
for p in range(13,PMAX):
    if not sieve[p] or 1155%p==0: continue
    ds=base+[d*p for d in base]; c=1155*p; sig=2304*(p+1); s=sig-c
    m=np.zeros(sig+1,bool); m[0]=True
    for d in ds: m[d:]|=m[:-d].copy()
    idx=np.arange(6,sig+1,12)
    miss=idx[~m[idx]]
    if sig<2*c: miss=miss[(miss<=s)|(miss>=c)]
    tested+=1
    if len(miss):
        extra+=1; first=first or p
        print(p,"deficient" if sig<2*c else "abundant",len(miss),miss[:8].tolist(),flush=True)
print(f"primes tested {tested}; with E=6 mod 12 gaps outside the middle window: {extra}; first {first}")

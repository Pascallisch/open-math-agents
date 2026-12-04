"""Independent exponent-first quadratic-residue check of every squarefree kernel through five million."""
from bisect import bisect_right
from hashlib import sha256
from math import gcd,isqrt
import json,sys
from sympy import primerange,divisor_sigma,isprime

def kernels(maxK):
    primes=list(map(int,primerange(7,maxK+1)))
    out=[p for p in primes if p%24==1]
    for i,p in enumerate(primes):
        if p*p>=maxK:break
        for q in primes[i+1:bisect_right(primes,maxK//p)]:
            if (p*q)%24==1:out.append(p*q)
    return sorted(out)

def run(B):
    assert B<=5000000
    Ks=kernels(B)
    probes=list(map(int,primerange(5,300)))
    masks={};width=(len(Ks)+7)//8
    for p in probes:
        qr={pow(i,2,p) for i in range(1,p)}
        positive=bytearray(width);negative=bytearray(width)
        for idx,K in enumerate(Ks):
            r=K%p
            if not r:continue
            ar=positive if r in qr else negative
            ar[idx>>3]|=1<<(idx&7)
        masks[p]=qr,int.from_bytes(positive,'little'),int.from_bytes(negative,'little')
    full=(1<<len(Ks))-1; hits=[];residue_pairs=0;divisible=0;el=0
    for ell in map(int,primerange(3,40001)):
        el+=1
        mask=full
        for p,(qr,pos,neg) in masks.items():
            hmod=(2*pow(3,ell,p)-5)%p
            if hmod:
                mask&=pos if hmod in qr else neg
            if not mask:break
        while mask:
            local=mask&-mask;mask-=local
            K=Ks[local.bit_length()-1];residue_pairs+=1
            if (2*pow(3,ell,K)-5)%K:continue
            divisible+=1
            H=2*3**ell-5;x=isqrt(H//K)
            if H!=K*x*x:continue
            hits.append([K,ell,x,H,int(divisor_sigma(H)),8*3**(ell-1)-4,bool(isprime((3**ell-1)//2))])
    print(json.dumps(dict(K_bound=B,kernel_count=len(Ks),prime_exponents=el,residue_pairs=residue_pairs,
                          divisibility_pairs=divisible,hits=hits),separators=(',',':')))

if __name__=='__main__':run(int(sys.argv[1]))

"""Lexicographic 120-pair reproduction from the exact R370 inequalities, beta=1."""
from math import isqrt

def primality(n):
    return n >= 2 and all(n%i for i in range(2,isqrt(n)+1))

for A in (315,1155,35595):
    coins = [i for i in range(1,A+1) if A%i==0]
    M=sum(coins)
    T=M-A
    D=A-T
    bits=1
    for i in coins:
        bits |= bits<<i
    mask = bits.to_bytes((M+8)//8,'little')
    def reaches(t):
        return 0<=t<=M and mask[t>>3]>>(t&7)&1
    primes=[n for n in range(A-2,(3*A-2*D-8)//2+T,2) if primality(n)]
    count=pairs=0
    for p in primes:
        if pairs==120 or 2*p>3*A-2*D-8:
            break
        for q in primes:
            if q-p<=D+4 or q<3*p-M+2:
                continue
            if q-p>T-5 or pairs==120:
                break
            pairs+=1
            for e in range(6*(M//6+1),4*p,6):
                if e<=p+M:
                    ok=reaches(e-p) or reaches(e-q)
                elif e<3*p:
                    ok=reaches(e-q)
                else:
                    ok=reaches(e-3*p) or reaches(e-p-q)
                assert ok,(A,p,q,e)
                count+=1
    assert pairs==120
    print(A,'eligible pairs',pairs,'tested',count)

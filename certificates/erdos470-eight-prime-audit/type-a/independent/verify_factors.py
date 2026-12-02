"""Check every reported type-A gcd and emit its certified large prime factors."""
from math import isqrt,prod
from pathlib import Path
from sys import argv
from sympy import factorint
M=815634435; LOW=2*M-8; HIGH=3*M

def main(gcdfile,factorfile):
    sieve=bytearray([1])*(isqrt(HIGH)+1)
    for p in range(2,isqrt(len(sieve)-1)+1):
        if sieve[p]:sieve[p*p::p]=bytes((len(sieve)-1-p*p)//p+1)
    small=[p for p in range(2,len(sieve)) if sieve[p]]
    cache={};records={};lines=0
    with Path(gcdfile).open() as src:
        for line in src:
            R,g=map(int,line.split());lines+=1
            assert R%g==0 and g>LOW
            assert R not in records or records[R]==g
            records[R]=g
    factors=0
    with Path(factorfile).open('w') as output:
        for R,g in sorted(records.items()):
            if g not in cache:
                entries=({g:1} if g<=HIGH else factorint(g))
                assert all(v==1 for v in entries.values()) and prod(entries)==g
                for z in entries:
                    assert LOW<z<=HIGH and all(z%p for p in small if p*p<=z)
                cache[g]=sorted(map(int,entries))
            zs=cache[g];factors+=len(zs)
            print(R,*zs,file=output)
    print('gcd records',lines,'distinct R',len(records),'certified R,z pairs',factors)

if __name__=='__main__':main(*argv[1:])

"""Exact finite order sieve for a dominant repeated prime in an odd deficiency-two input."""
from math import gcd, isqrt
from pathlib import Path
import json,sys

def primes(limit):
    s=bytearray(b'\x01')*(limit+1)
    s[:2]=b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if s[p]:
            s[p*p::p]=b'\0'*((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if s[p]]

def run(limit, wheel, jsonfile):
    # p=3,5,17 are excluded by the proved p=1 mod24 condition.
    bases=[p for p in primes(limit) if p%24==1 and pow(p,2,5)==1 and pow(p,8,17)==1]
    candidates=set(bases)
    reasons={}
    for q in primes(wheel)[1:]:
        k=(q-1)&-(q-1)
        if k>16:
            continue
        generator=2
        while pow(generator,(q-1)//2,q)==1:
            generator+=1
        root=pow(generator,(q-1)//k,q)
        for j in range(1,k,2):
            start=pow(root,j,q)
            for p in range(start,limit+1,q):
                if p in candidates:
                    candidates.remove(p)
                    reasons[p]=q
    print('bound',limit,'wheel prime bound',wheel,'input',len(bases),'covered',len(reasons),'remaining',len(candidates))
    print('first remaining',sorted(candidates)[:20])
    assert all(pow(p,16,q)==1 and pow(p,(q-1)//2,q)==q-1 for p,q in reasons.items())
    Path(jsonfile).write_text(json.dumps({'limit':limit,'wheel':wheel,'reasons':reasons,'remaining':sorted(candidates)})+'\n')
if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])

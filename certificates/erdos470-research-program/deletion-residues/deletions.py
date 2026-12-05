"""All odd integers up to LIMIT. Exact membership via Python integer bitsets."""
from collections import Counter
from functools import lru_cache
from math import isqrt
import json

LIMIT = 3000000
least = [0]*(LIMIT+1)
for p in range(3,isqrt(LIMIT)+1,2):
    if least[p] == 0:
        for n in range(p*p,LIMIT+1,2*p):
            if least[n]==0:
                least[n]=p

def factor(n):
    blocks = []
    while n>1:
        p = least[n] or n
        v = 1
        while n%p==0:
            n//=p
            v*=p
        blocks.append((p,v))
    return blocks

def proper(n):
    divisors=[1]
    for p,v in factor(n):
        old=divisors[:]
        while v>1:
            divisors.extend(x*v for x in old)
            v//=p
    return sorted(divisors)[:-1]

@lru_cache(maxsize=1000)
def deletion(h):
    B,total,delta=1,0,1
    for z in proper(h):
        delta=max(delta,z-total)
        B |= B<<z
        total+=z
    holes=(~B)&((1<<(total//2+1))-1)
    F=max(1,holes.bit_length())
    return total,delta,F,B

counts=Counter()
examples=[]
for n in range(3,LIMIT+1,2):
    blocks=factor(n)
    S=1
    for p,v in blocks:
        S*=(p*v-1)//(p-1)
    E=S-2*n
    if E<=0:
        continue
    if any(S//((p*v-1)//(p-1))*((v-1)//(p-1))>=2*(n//p) for p,v in blocks):
        continue
    counts['odd primitive abundant']+=1
    checks=[]
    residue_proofs=[]
    for p,v in blocks:
        h=n//v
        s,delta,F,B=deletion(h)
        S_h=s+h
        Y=B | (B<<h)
        r=S_h%p
        start=1 if r==0 else 0
        upper=S_h//p-1
        width=0
        while (Y>>(r+p*(start+width)))&1:
            width+=1
        residue_proofs.append(width>=delta and start+width-1+s>=upper)
        checks.append((p,v,s,delta,F,s>=2*F and s-2*F+1>=p*delta))
    if any(residue_proofs) or any(z[-1] and E>=z[-2] for z in checks):
        counts['direct semiperfection from a run or a center spanning the excess']+=1
    if any(residue_proofs):
        counts['some initial residue run']+=1
    if any(residue_proofs) or any(row[-1] for row in checks):
        counts['one or both tests available']+=1
    if any(row[-1] for row in checks):
        counts['some passing deletion']+=1
    else:
        counts['no passing deletion']+=1
        if len(examples)<5:
            examples.append(dict(n=n,E=E,rows=checks,residue_tests=residue_proofs))
print(json.dumps(dict(counts=counts,examples=examples),indent=2))

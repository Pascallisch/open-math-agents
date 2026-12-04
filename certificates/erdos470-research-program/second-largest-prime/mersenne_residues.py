"""Verify every fixed-cofactor completion by enumerating tails first."""
from math import gcd, isqrt, prod
import numpy as np

B = 5_000_000

def sigma_odd():
    # Multiplicative sieve on odd indices. Multiply by (p+1) for all multiples,
    # then correct each group of p^a multiples by its successive exact ratio.
    vals=np.ones((B+1)//2, dtype=np.int64)
    for p in range(3,B+1,2):
        if vals[p//2] != 1: continue
        power=p
        old=1
        sigma=1+p
        while power<=B:
            row=vals[power//2::power]
            row//=old
            row*=sigma
            power*=p
            old,sigma=sigma,sigma+power
    return vals

def tail_progression(m, j):
    modulus=1<<max(0,j-1)
    residue=-pow(m,-1,modulus)%modulus
    return (residue if residue%2 else residue+modulus), max(2,modulus)

def run():
    sig=sigma_odd()
    assert np.max(sig)<1<<26
    # Every tail prime is strictly below the odd part of sigma(H). Cover
    # all possible lengths using its observed (larger) maximum.
    js=[]
    for j in range(2,27):
        q=(1<<j)-1
        if all(q%d for d in range(2,isqrt(q)+1)):
            js.append(j)
    checked=hits=0
    for mask in range(1<<len(js)):
        tail=[j for i,j in enumerate(js) if mask&(1<<i)]
        length=sum(tail)
        m=prod((1<<j)-1 for j in tail)
        start,step=tail_progression(m,length)
        # A candidate must have 2^(length−1) dividing H*m+1.
        for h in range(start,B+1,step):
            if gcd(h,m)!=1: continue
            checked+=1
            if (int(sig[h//2])<<length) == 2*h*m+2:
                print("actual candidate",h,tail)
                hits+=1
    m=7*31
    start,step=tail_progression(m,8)
    planted=next(h for h in range(start,10000,step) if h>40 and gcd(h,m)==1)
    s=(2*planted*m+2)//256
    assert (s<<8)==2*planted*m+2
    print('max sigma',int(np.max(sig)),'Mersenne lengths',js,'tail subsets',1<<len(js),
          'coprime progression members',checked,'actual hits',hits)
    print('planted two-prime completion',planted,s)
    assert hits==0

if __name__=='__main__':
    run()

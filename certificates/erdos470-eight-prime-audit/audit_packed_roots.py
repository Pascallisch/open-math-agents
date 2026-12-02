"""Find fifth primes for which the scaled proper-divisor list covers every completion."""
from math import gcd,isqrt

def prime(n):
    return n>=2 and all(n%r for r in range(2,isqrt(n)+1))

def data(p):
    base=[3,5,7,11,p]
    ds=[1]
    for t in base:ds += [t*d for d in ds]
    ds.sort()
    m=ds.pop()
    target=sum(ds)
    sigma=m+target
    partial=0
    gap=0
    bits=1
    for d in ds:
        gap=max(gap,d-partial)
        bits |= bits<<d
        partial+=d
    assert partial==target
    missing=(~bits)&((1<<(1+target//2))-1)
    margin=max(1,missing.bit_length())
    common=gcd(2*m,sigma)
    eligible=[e for e in range(common,margin,common) if e>=10002 and e%6==0 and gcd(e//6,6)==1]
    if any(not bits>>e & 1 for e in eligible):return None
    width=target-2*margin+1
    if 12*m*gap>common*width or (target-margin)*(p+1)<sigma:
        return None
    return margin,gap,common

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    hits={}
    for p in range(389,2298):
        if prime(p):
            r=data(p)
            if r:hits[p]=r
    print('Count',len(hits),'primes',','.join(map(str,hits)))
    print('Margin range',min(l for l,g,c in hits.values()),max(l for l,g,c in hits.values()),
          'gap range',min(g for l,g,c in hits.values()),max(g for l,g,c in hits.values()))

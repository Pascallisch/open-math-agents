"""For each 7-adic layer, maximize abundancy with a cap on its supplier count."""
from math import prod, isqrt

def primes_to(limit):
    flags=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            for n in range(p*p,limit+1,p):
                flags[n]=0
    return [p for p in range(11,limit+1) if flags[p] and p%3==2 and p!=41]

def first_feasible(k,j,primes,omitted):
    modulus=7**j
    candidates=[q for q in primes if q!=omitted]
    free=[q for q in candidates if (q*q+q+1)%modulus]
    constrained=[q for q in candidates if (q*q+q+1)%modulus==0]
    assert len(free)>=k and len(candidates)>=k
    natural=len([q for q in candidates[:k] if (q*q+q+1)%modulus==0])
    def abundant(t):
        qs=constrained[:t]+free[:k-t]
        return 4*prod(q*q+q+1 for q in qs)>7*prod(q*q for q in qs)
    if not abundant(natural):
        return None
    lo,hi=-1,natural
    while hi-lo>1:
        mid=(lo+hi)//2
        if abundant(mid):
            hi=mid
        else:
            lo=mid
    return hi

if __name__=='__main__':
    primes=primes_to(110000)
    for k in [201,202,205,210,250,500,1000,2000,2703,2704]:
        bounds=[]
        for omit in [11,23]:
            per=[first_feasible(k,j,primes,omit) for j in (1,2,3,4,5)]
            if None not in per:
                bounds.append((omit,per,sum(per)-1))
        print(k,bounds)

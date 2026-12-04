"""Necessary prime divisors at rank 57 from independent rational interval bounds."""
from math import isqrt,prod

pool=[p for p in range(7,4096,6) if all(p%k for k in range(2,isqrt(p)+1))]
def compatible(a,b):
    return (a+1)%b and (b+1)%a

def threshold(k,ban,numerator=3,denominator=2):
    # Every admissible set excludes at least one endpoint of the conflicting pair.
    # Branch only on exclusions. Deduplicate candidate states at fixed k.
    from functools import lru_cache
    @lru_cache(None)
    def solve(avail):
        top=avail[:k]
        assert len(top)==k
        if denominator*prod(p+1 for p in top)<=numerator*prod(top):return False
        for i,a in enumerate(top):
            for b in top[i+1:]:
                if not compatible(a,b):
                    return solve(tuple(p for p in avail if p!=a)) or solve(tuple(p for p in avail if p!=b))
        return True
    return solve(tuple(p for p in pool if p!=ban))
if __name__=='__main__':
    # Only primes of one legal, above-threshold support can possibly be forced.
    ok=[]
    for p in pool:
        if all(compatible(p,q) for q in ok):ok.append(p)
        if len(ok)==57:break
    assert 2*prod(p+1 for p in ok)>3*prod(ok)
    must=[p for p in ok if not threshold(57,p)]
    print('forced primes',len(must),*must)
    print('minimum rank 55 reaches threshold',threshold(55,0))

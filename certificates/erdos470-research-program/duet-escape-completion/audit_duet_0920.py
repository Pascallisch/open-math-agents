"""Independent direct enumeration and divisor-subset recovery for Duet checkpoint 8."""
from itertools import combinations
from math import prod, isqrt
from collections import Counter


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def divs(n):
    return sorted({v for i in range(1,isqrt(n)+1) if n%i==0 for v in (i,n//i)})


def bits(ds):
    b=1
    for d in ds: b |= b<<d
    return b


def solve(c,window,w):
    core=divs(c); S=sum(core); s=S-c; base_bits=bits(core)
    primes=[i for i in range(s-4,s+window+w) if prime(i) and c%i]
    stats=Counter()
    unresolved=[]
    for q in [p for p in primes if p<s+window]:
        R=[r for r in primes if q<r<q+w]
        for depth in range(4):
            for tail in combinations(R,depth):
                ps=(q,)+tail
                n=c*prod(ps)
                E=S*prod(p+1 for p in ps)-2*n
                if E<=0: continue
                # Duet stops at the first abundant prefix.
                if tail and S*prod(p+1 for p in ps[:-1])>2*n//ps[-1]: continue
                stats["first_abundant"]+=1
                small=bits(core)
                tail_ds=[1]
                for p in ps:
                    tail_ds += [p*x for x in tail_ds]
                bigger=sorted((t*d for t in tail_ds[1:] for d in core if t*d<=E and t*d<n),reverse=True)
                # All omitted divisors are distinct because the fresh factors are coprime to c.
                residual=E
                for d in bigger:
                    if d<=residual:
                        residual-=d
                if (base_bits>>residual)&1:
                    stats["base_greedy"]+=1
                    continue
                # Reserve all divisors below an absolute cutoff, and permit one greedy change
                # before that final exact small subset test.
                done=False
                for cap in (2000,5000):
                    ds=[d for d in bigger if d>cap]
                    lowbits=bits(core+[d for d in bigger if d<=cap])
                    preserve=max(0,(lowbits.bit_length()-1)//2)
                    for minimum in (0, 100, preserve):
                        residual=E
                        for d in ds:
                            if d<=residual-minimum:
                                residual-=d
                        if residual<lowbits.bit_length() and (lowbits>>residual)&1:
                            done=True
                            break
                    if done: break
                if done:stats["reserved_greedy"]+=1
                else:unresolved.append((n,E,ps))
    print(c,window,w,dict(stats),"unresolved",len(unresolved),unresolved[:1],flush=True)
    return unresolved


if __name__=="__main__":
    for n in (315*311,315*313,315*317,315*311*11,315*313*11,315*317*11):
        ds=divs(n)[:-1]
        print("proper gaps",n,sum(ds)+1-bits(ds).bit_count())
    counts=[solve(c,15,300) for c in (315,1155,1365)]
    counts.append(solve(315,60,300))
    assert not any(counts)

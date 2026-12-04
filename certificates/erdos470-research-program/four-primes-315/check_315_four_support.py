"""All possibly abundant 315 supports at four fresh arbitrary powers after p>=311."""
from bisect import bisect_right
from itertools import combinations
from math import gcd,isqrt,prod


def primes_up_to(n):
    sieve=bytearray([1])*(n+1)
    sieve[:2]=bytes(2)
    for i in range(2,isqrt(n)+1):
        if sieve[i]:sieve[i*i::i]=bytes((n-i*i)//i+1)
    return [i for i in range(n+1) if sieve[i]]


def triples():
    # 315 has deficiency six. p<420 and all first two saturated prefixes are deficient.
    base=primes_up_to(2000)
    out=[]; finalmax=0; cubeboxes=[]; pairs=set()
    for p in (p for p in base if 311<=p<420):
        for q in base[bisect_right(base,p):]:
            if 624*p*q**3<=630*(p-1)*(q-1)**3:break
            pairs.add((p,q))
            for r in base[bisect_right(base,q):]:
                if 624*p*q*r**2<=630*(p-1)*(q-1)*(r-1)**2:break
                A=624*p*q*r; B=630*(p-1)*(q-1)*(r-1)
                if A>=B:
                    assert (p,q,r)==(311,313,317)
                    # At least two repeated exponents have a semiperfect divisor.
                    # With at most one, saturating p maximizes its index over singletons.
                    A=624*p*(q+1)*(r+1);B=630*(p-1)*q*r
                    cubeboxes.append((p,q,r))
                assert A<B
                # A*t/(t-1)>B iff t<B/(B-A).
                M=(B-1)//(B-A)
                finalmax=max(finalmax,M)
                out.append((p,q,r,M))
            assert 624*p*q*base[-1]**2<=630*(p-1)*(q-1)*(base[-1]-1)**2
        assert 624*p*base[-1]**3<=630*(p-1)*(base[-1]-1)**3
    assert cubeboxes==[(311,313,317)]
    return out,pairs,finalmax

if __name__=="__main__":
    rows,pairs,ma=triples(); primes=primes_up_to(ma)
    numbers=[(p,q,r,M,max(0,bisect_right(primes,M)-bisect_right(primes,r))) for p,q,r,M in rows]
    viable=[t for t in numbers if t[-1]]
    print("strict p>=311, provisional pairs",len(pairs),"provisional triples",len(rows))
    print("viable bases",len(set(t[0] for t in viable)),"pairs",len(set(t[:2] for t in viable)),"triples",len(viable),"four-supports",sum(t[-1] for t in viable))
    print("component maxima",*[max(t[i] for t in viable) for i in range(3)],"largest formal last",ma)
    print("largest formal upper-bound triple",max(rows,key=lambda t:t[3]))
    print("exceptional at-most-one-repeater row",[t for t in numbers if t[:3]==(311,313,317)])

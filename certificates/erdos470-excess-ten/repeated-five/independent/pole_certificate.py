"""Exact Lucas primality and divisor certificate for the large projected interval."""
from itertools import combinations, count
from math import gcd, isqrt, prod


FACTORS = (15971,17471,32074449947,8053027999116769712432746129)
K = prod(FACTORS)
DECOMPOSITION = {
    8053027999116769712432746129: (2,2,2,2,3,17,2302709,4285781165428505287),
    4285781165428505287: (2,3,199,397,38461,235079407),
    32074449947: (2,7,11,23,9055463)
}


def certified_prime(n):
    if n not in DECOMPOSITION:
        # The largest such leaf is 235,079,407 (15,331 trial divisors).
        return 2<=n<=235079407 and all(n%d for d in range(2,isqrt(n)+1))
    factors=DECOMPOSITION[n]
    assert prod(factors)==n-1
    assert all(certified_prime(p) for p in set(factors))
    for witness in count(2):
        if pow(witness,n-1,n)==1 and all(gcd(pow(witness,(n-1)//p,n)-1,n)==1
                                         for p in set(factors)):
            return True
        assert witness<1000


def pole(a,d,e):
    target=a*(a+d)-e*d
    assert target==K and all(certified_prime(p) for p in FACTORS)
    pairs=[]
    for length in range(len(FACTORS)+1):
        for sub in combinations(FACTORS,length):
            f=prod(sub)
            if (a+f)%d:continue
            h=K//f
            if f>=h or (a+h)%d:continue
            pairs.append(((a+f)//d,(a+h)//d))
    return pairs


if __name__=='__main__':
    v=10738512851054982491113
    s=17209155209796444487680
    x=125
    A=(5*x-1)*s; D=8*x*v-A; g=gcd(A,D)
    pairs=pole(A//g,D//g,40//g)
    print('reduced exceptional K', K)
    print('proved prime factors',*FACTORS)
    print('positive divisors checked',2**len(FACTORS),'ordered integral prime-coordinate candidates',pairs)
    assert not pairs

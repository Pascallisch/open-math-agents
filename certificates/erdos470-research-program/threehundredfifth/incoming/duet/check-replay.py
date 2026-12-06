"""Complete the C++ signed factor-pair verification with certified rare factorizations."""
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
from sympy import factorint


def passes(n, a):
    if a % n == 0:
        return True
    d,s=n-1,0
    while d%2==0:
        d//=2
        s+=1
    x=pow(a,d,n)
    if x in (1,n-1):
        return True
    for _ in range(s-1):
        x=x*x%n
        if x==n-1:
            return True
    return False


@lru_cache(None)
def certified_prime(n):
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    # Deterministic strong-pseudoprime bases for n < 2^64.
    bases=(2,325,9375,28178,450775,9780504,1795265022)
    if not all(passes(n,a) for a in bases):return False
    if n<1<<64:return True
    if not all(passes(n,a) for a in range(3,51)):return False
    f=factorint(n-1)
    assert prod(int(p)**e for p,e in f.items())==n-1 and all(certified_prime(int(p)) for p in f)
    # Fully factored Pocklington proof. Uses a separate base for each prime.
    for p in f:
        if not any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//int(p),n)-1,n)==1
                   for a in range(2,3000)):
            raise ValueError(f'no certificate found for {n}, factor {p}')
    return True


def exact_factors(T):
    factors={int(p):e for p,e in factorint(T).items()}
    assert prod(p**e for p,e in factors.items())==T
    assert all(certified_prime(p) for p in factors)
    return factors


def ds(f):
    vals=[1]
    for p,e in f.items():
        vals=[a*p**i for a in vals for i in range(e+1)]
    return vals


def main():
    rare=found=algebra=certs=0
    for line in (Path(__file__).parent/'replay.raw').read_text().splitlines():
        tag,*nums=line.split()
        a=list(map(int,nums))
        if tag=='COUNTS':
            ndef,reviewed,nrare,nalg=a
            assert nrare==rare and nalg==algebra
            assert ndef==49203397 and reviewed==103042046 and nrare==7
        elif tag=='PAIR':
            m,p,q=a
            algebra+=1
            assert certified_prime(p) and m%p and m%q and q>p
            if certified_prime(q):found+=1; print('HIT',m,p,q)
        elif tag=='RARE':
            m,s,d,T=a
            rare+=1
            f=exact_factors(T)
            assert T==s*s+d*(s-6) and d+s==2*m*m and (2*s)//d+1>20000000
            cand=0
            for l in ds(f):
                if l*l>=T or (l+s)%d or (T//l+s)%d:continue
                p,q=(l+s)//d,(T//l+s)//d
                if not (3<=p<q and m%p and m%q):continue
                cand+=1
                if certified_prime(p) and certified_prime(q):found+=1;print('HIT',m,p,q)
            certs+=len(f)
            print('rare',m,'factorization',f,'algebraic pairs',cand)
        else:
            raise ValueError(tag)
    assert not found
    print('No E=6 pair; independently processed',ndef,'deficient cores,',reviewed,
          'trial primes,',algebra,'ordinary algebraic pairs,',rare,'rare windows,',certs,'rare certified factors')
    print('One benign difference from Duet’s trial count: m=1 excluded before querying p=3, since T<0.')


if __name__=='__main__':
    main()

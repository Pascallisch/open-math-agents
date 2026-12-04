"""Independent enclosure of all near-two indices in the two large-prime projections."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

EPS=F(174243892451,10**24)
ETA=EPS+F(1,2**110)
LOW=2-ETA
HIGH=2+F(1,2**110)

@lru_cache(None)
def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

def binary_lengths():
    ans=[2]
    for j in range(3,127,2):
        if not prime(j):continue
        q=2**j-1
        s=4
        for _ in range(j-2):s=(s*s-2)%q
        if not s:ans.append(j)
    return ans

@lru_cache(None)
def index(q,e):
    return F(q,q-1) if e==0 else F(q**(e+1)-1,(q-1)*q**e)

def choices(q,first):
    e=first
    while q**(e+1)<2**120:
        yield e
        e+=1
    yield 0  # All omitted exponents are represented by the saturated index.

def ceiling(x):
    return -((-x.numerator)//x.denominator)

def main():
    base=prod(F(2**j,2**j-1) for j in (2,3,5))
    portions=[base]
    for j in binary_lengths():
        if j>5:
            portions.extend([x*F(2**j,2**j-1) for x in portions])
    # Each of at most three saturation factors has relative loss at most 2^-120.
    # All omitted singleton lengths j>=127 together contribute at most 1/(1-2^-126).
    lower=(1-F(1,2**120))**3
    higher=1/(1-F(1,2**126))
    assert 2/lower < HIGH and (2-EPS)/higher > LOW
    for q,last in ((59,667867),(109,10078039)):
        old=[(a,b) for a in (2,5) for b in choices(q,2)] if q==59 else [(5,b) for b in choices(q,1)]+[(a,1) for a in choices(5,6)]
        cells=integers=primes=tests=0
        for a,b in old:
            core=index(5,a)*index(q,b)
            for mask in portions:
                A=core*mask
                cells+=1
                if A*(1+F(1,last))>HIGH or A*F(10001,10000)<LOW:continue
                assert A<LOW
                # Necessary even when the final exponent is replaced by infinity.
                low=max(10001,ceiling(A/(HIGH-A)))
                upper=min(last,int(LOW/(LOW-A)))
                for r in range(low,upper+1):
                    integers+=1
                    if not prime(r) or r&(r+1)==0:continue
                    primes+=1
                    for e in choices(r,1):
                        tests+=1
                        assert not LOW<=A*index(r,e)<=HIGH,(q,a,b,r,e)
        print('pair',5,q,'mask/exponent cases',cells,'integers in range',integers,'admissible primes',primes,'exponent tests',tests)
    print('Every deficient index in these projections is below two by more than',EPS)

if __name__=='__main__':
    main()

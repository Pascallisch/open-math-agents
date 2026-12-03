"""Exact proper-divisor holes, tail-prime exceptions, and lower bounds on tail rank."""
from fractions import Fraction
from heapq import merge
from itertools import product
from math import gcd, isqrt, prod

BASE = (3, 5, 7, 11, 577, 665303)
M = prod(BASE)
SIGMA = prod(p+1 for p in BASE)
LAST = BASE[-1]
WHEEL = 2310


def divisors(primes):
    return sorted(prod(row) for row in product(*[(1,p) for p in primes]))


def small_prime(n):
    return n>2 and n%2==1 and all(n%d for d in range(3,isqrt(n)+1,2))


def layers(a,b,shifts):
    for lo,hi in shifts:
        for k in range(lo,hi+1):
            yield a+k*LAST,b+k*LAST


def seed_holes():
    u=prod(BASE[:-1])
    ds=divisors(BASE[:-1])[:-1]
    s=sum(ds)
    bits=1
    for d in ds:
        bits |= bits << d
    assert ((1<<(s+1))-1)^bits == (1<<2)|(1<<(s-2))
    spans=((0,1),(3,s-3),(s-1,s))
    proper=ds+[u]+[LAST*d for d in ds]
    assert sorted(proper)==divisors(BASE)[:-1]
    streams=[layers(a+t,b+t,spans) for t in (0,u) for a,b in spans]
    right=-1
    holes=set()
    for a,b in merge(*streams):
        if a>right+1:
            holes.update(range(right+1,a))
        right=max(right,b)
    assert right==SIGMA-M and len(holes)==164
    return holes,right


def split_primes(E,holes,total):
    # A remaining candidate q fails the representation q + (E-q).
    first=sorted({E-h for h in holes if E-h>LAST and small_prime(E-h)})
    usable=[]
    survivors=[]
    for q in first:
        # All y in this loop are small for the surviving large q. It usually stops at y=3.
        for y in range(1,E//q+1):
            x=E-y*q
            if y<=total and y not in holes and x not in holes:
                usable.append((q,y))
                break
        else:
            survivors.append(q)
    # A permitted small prime in this list can occur only alone in a sum up to E.
    assert all(3*q>E for q in survivors)
    assert len(survivors)<2 or survivors[0]+survivors[1]>E
    restricted=[q for q in survivors if gcd(q+1,M//3)==1]
    return survivors,restricted,usable


def primes_through(limit):
    flags=bytearray([1])*(limit+1)
    flags[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p]=bytes((limit-p*p)//p+1)
    return (q for q in range(LAST+2,limit+1,2) if flags[q])


def small_rank(E,exceptions,squarefree):
    num,den=SIGMA,2*M
    count=0
    for q in primes_through(2800000):
        if q<=E and q not in exceptions:
            continue
        if squarefree and gcd(q+1,M//3)!=1:
            continue
        count+=1
        num*=q+1 if squarefree else q
        den*=q if squarefree else q-1
        if num>den:
            return count,q
    raise ArithmeticError('Prime table does not reach the crossing.')


def large_rank(E,exceptions,squarefree):
    admissible=sum(gcd(a,WHEEL)==1 and (not squarefree or gcd(a+1,385)==1)
                   for a in range(WHEEL))
    need=Fraction(2*M,SIGMA)
    for q in exceptions:
        need*=Fraction(q,q+1) if squarefree else Fraction(q-1,q)
    assert need>1
    D=admissible*(E+1-WHEEL)
    denominator=need.denominator**WHEEL
    target=D**admissible*need.numerator**WHEEL
    def possible(k):
        return denominator*(D+WHEEL*k)**admissible>target
    lo,hi=0,500000000
    assert not possible(lo) and possible(hi)
    while hi-lo>1:
        mid=(lo+hi)//2
        if possible(mid):
            hi=mid
        else:
            lo=mid
    return len(exceptions)+hi,admissible


def main():
    assert all(small_prime(p) for p in BASE)
    holes,T=seed_holes()
    excesses=sorted(E for E in holes if E%12==6 and E%9 and gcd(E,M)==3 and gcd(E,SIGMA)==6)
    assert excesses==[665286,1331718,2661198,442609454442,442611450354]
    print('seed',M,'proper-divisor total',T,'missing sums',len(holes))
    for E in excesses:
        raw,restricted,filled=split_primes(E,holes,T)
        print('excess',E,'all exponents',raw,'squarefree gcd-three',restricted,'extra representations',filled)
        for sf,allowed in ((False,raw),(True,restricted)):
            if E<3000000:
                rank,last=small_rank(E,allowed,sf)
                print('squarefree' if sf else 'all exponents','at least',rank,'appended primes, final prime in lower-bound test',last)
            else:
                rank,classes=large_rank(E,allowed,sf)
                print('squarefree' if sf else 'all exponents','at least',rank,'appended primes, wheel classes',classes)
    for E in excesses:
        print('at predecessor deficiency 6',E,'forced common divisor of q and m/3',gcd(E//6+1,M//3))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    main()

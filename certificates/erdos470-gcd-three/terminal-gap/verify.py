"""Exact divisor sums and final-prime constants for the squarefree gcd-three seed."""
from heapq import merge
from itertools import product
from math import gcd, isqrt, prod

PRIMES = (3, 5, 7, 11, 577, 665303)


def divisors(primes):
    return sorted(prod(row) for row in product(*[(1,p) for p in primes]))


def translated_intervals(start, end, weights, p):
    for left, right in weights:
        for k in range(left,right+1):
            yield start+k*p, end+k*p


def verify_interval(seed, p, margin):
    small=divisors(PRIMES[:-1])[:-1]
    s=sum(small)
    bits=1
    for d in small:
        bits |= bits << d
    full=(1<<(s+1))-1
    assert full ^ bits == (1<<2) | (1<<(s-2))
    spans=((0,1),(3,s-3),(s-1,s))
    all_parts=small + [seed] + [p*d for d in small]
    assert sorted(all_parts)==divisors(PRIMES)[:-1]
    T=sum(all_parts)
    # Independently check the residue argument covering the same interval.
    def in_small(x):
        return 0 <= x <= s and x not in (2,s-2)
    offset=seed-p
    assert all(in_small(j) or in_small(j-offset) or in_small(j+p-offset) for j in range(p))
    assert (s-2)*p-1 >= T//2 and margin == 5*p
    streams=[translated_intervals(a+shift,b+shift,spans,p) for shift in (0,seed) for a,b in spans]
    right=margin-1
    for a,b in merge(*streams):
        if b<=right:
            continue
        assert a<=right+1, (right+1,a)
        right=b
        if right>=T-margin:
            break
    assert right>=T-margin
    return T


def main():
    assert all(all(p%k for k in range(2,isqrt(p)+1)) for p in PRIMES)
    seed=prod(PRIMES[:-1])
    p=PRIMES[-1]
    m=seed*p
    sigma=prod(x+1 for x in PRIMES)
    L=5*p
    T=verify_interval(seed,p,L)
    total=gap=0
    first_gap=None
    for d in divisors(PRIMES)[:-1]:
        if d-total>gap:
            gap=d-total
            first_gap=(d,total)
        total+=d
    assert (m,sigma,T,L,gap,first_gap)==(443381204805,885993320448,442612115643,3326515,26,(665303,665277))
    assert total==T==sigma-m and sigma%36==0 and m%3==0 and m%9!=0
    permitted=[d for d in range(1,79) if d%12==6 and d%9 and gcd(d,m)==3]
    assert permitted==[6,78]
    room=T-2*L+1
    assert 78*room>2*m*gap and 6*room<2*m*gap
    E=665286
    modulus=sigma//6
    tail_residue=pow(m//3,-1,modulus)
    last_residue=(-E//6)%modulus
    assert (m//3*tail_residue-1)%modulus==0
    assert (m//3*tail_residue-1-E//6-last_residue)%modulus==0
    assert E<p and E>sum(divisors(PRIMES[:-1])[:-1]) and E<seed
    print('m',m,'sigma(m)',sigma,'margin',L,'list total',T,'gap',gap,'first realizes at',first_gap)
    print('deficiencies allowed through 78',permitted,'room',room,'78*room',78*room,'2*m*gap',2*m*gap)
    print('at E',E,'and deficiency 6: modulus',modulus,'r residue',tail_residue,'q residue',last_residue)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    main()

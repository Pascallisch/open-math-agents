"""Exact independent controls of the central-gap argument and the exterior-prime test."""
from itertools import combinations, product
from math import gcd, isqrt
from collections import Counter


def divisors(n):
    low=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(low)|{n//d for d in low})


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def sigma_power(p,a):
    return sum(p**j for j in range(a+1))


def residue_obstruction(a,b,E):
    for p,q in product((1,5,7,11),repeat=2):
        # Every prime under consideration is >m>=25 and coprime to 6.
        # Here m=1 mod 24, so S=−1 mod 12; E denotes its residue.
        if ((-sigma_power(p,a)*sigma_power(q,b)-2*p**a*q**b)-E)%12==0:
            return False
    return True


def odd_deficient_cores():
    counts=Counter()
    primes=[p for p in range(3,257,2) if prime(p)]
    for m in range(9,4001,2):
        if prime(m):
            continue
        S=sum(divisors(m))
        if S>=2*m:
            continue
        s=S-m
        # All ignored prime pairs have at least one prime above 256.
        eligible=[p for p in primes if p>s+1 and m%p]
        for p,q in combinations(eligible,2):
            if S*p*q <= 2*m*(p-1)*(q-1):
                counts['saturated pairs pruned']+=1
                continue
            for a,b in product(range(1,6),repeat=2):
                E=S*sigma_power(p,a)*sigma_power(q,b)-2*m*p**a*q**b
                assert not (s<E<m and E<p)
                counts['individual exponent pairs']+=1
        counts['deficient composite cores']+=1
    return dict(counts)


def quotient_controls():
    rows=[]
    for a in range(1,12):
        m=2**a
        S=2*m-1
        instances=0
        for k in range(2,S,2):
            p=S+k
            q=S+S*S//k
            if not prime(p) or not prime(q):
                continue
            assert q>p and gcd(m,p*q)==1
            n=m*p*q
            E=S*(p+1)*(q+1)-2*n
            assert E==S+S*S%k and S<E<p
            # Direct small-divisor certificate using the full core sum.
            assert sum(divisors(m))==S
            instances+=1
        rows.append((m,instances))
    assert rows[0]==(2,1) and rows[1][1]>=1
    return rows


def check_local_cores():
    # Build every possible odd small-divisor support through 22 by adjoining
    # its individual divisors, then remove redundant multiples at the end.
    from math import lcm
    pool={1}
    for x in range(3,23,2):
        pool.update({lcm(n,x) for n in pool})
    acceptable=[]
    for h in sorted(pool):
        reached={0}
        for x in range(1,23,2):
            if h%x==0:
                reached|={x+u for u in reached if u+x<=22}
        if len(reached)>=21 and all(h%d for d in acceptable):
            acceptable.append(h)
    assert acceptable==[315,1155,1365,1785,6435,8415,9405]
    surviving={315:7,1155:3,1365:3,1785:3,9405:11}
    for h in [6435,8415]+[v*h for h,r in surviving.items() for v in (5,r)]:
        proper=divisors(h)[:-1]
        # A subset of proper divisors reaches the excess iff its complement reaches h.
        target=sum(proper)-h
        assert target>=0
        reach={0}
        for x in proper:
            reach|={u+x for u in reach if u+x<=target}
        assert target in reach
    for h in surviving:
        sums={0}
        for x in divisors(h):
            sums|={u+x for u in sums if u+x<=630}
        assert all(v in sums for v in range(6,630,12))
        assert (630 in sums)==(h!=315)
    print('Low-hole audit:',len(pool),'distinct supports, minimal cores',acceptable)


if __name__=='__main__':
    # The d=3 positive integer identities leave only these four exponent pairs.
    for a,b in ((1,1),(1,2),(2,2),(2,3)):
        assert all(residue_obstruction(a,b,E) for E in (0,11))
    print('No surviving residue mod 12 in either d=3 gap value at all four exponent patterns.')
    # At d=4, saturation at m-2,m+2 yields 16-2m; for d>=5 the
    # maximal saturated numerator is already negative at s>=4.
    for s in range(4,75):
        for d in range(4,75):
            delta=(2*s+d)*(s+2)*(s+4)-2*(s+d)*(s+1)*(s+3)
            assert delta==(4-d)*s*s+(10-2*d)*s+2*d
            if d>=5:
                assert delta<0
    for m in range(25,401,2):
        assert (2*m-4)*(m-2)*(m+2)-2*m*(m-3)*(m+1)==16-2*m
        assert 2*m*(m-5)*(m+1)*(m+3)-(2*m-6)*(m-4)*(m+2)*(m+4)==10*m*m-62*m-192
    print('Saturation expansions pass; odd composite sanity check:',odd_deficient_cores())
    print('Even almost-perfect quotient controls (core, pairs):',quotient_controls())
    check_local_cores()

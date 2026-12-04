"""Exact finite controls of the conductor, the missing residues, and the prefix."""
from collections import Counter
from math import gcd, isqrt, prod

BOUND = 500_000

def factors(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        result[n] = 1
    return result

def sigma(blocks):
    return prod((p**(e+1)-1)//(p-1) for p,e in blocks.items())

def discriminant(n,e):
    g = gcd(n,e)
    raw = 2*(n//g)*(e//g)
    sf = -prod(p for p,a in factors(raw).items() if a%2)
    return sf if sf%4==1 else 4*sf

def character(delta,p):
    a = pow(delta%p,(p-1)//2,p)
    return -1 if a==p-1 else a

def main():
    divisor_sums = [1]*(BOUND+1)
    for d in range(3,BOUND+1,2):
        for n in range(d,BOUND+1,2*d):
            divisor_sums[n] += d
    counts = Counter()
    for n in range(3,BOUND+1,2):
        s = divisor_sums[n]
        if s<=2*n:
            continue
        counts['odd abundant'] += 1
        e = s-2*n
        counts['odd excess' if e%2 else 'even excess'] += 1
        g = gcd(n,e)
        delta = discriminant(n,e)
        bases = factors(n)
        assert sigma(bases)==s
        for p in factors(s//g):
            if p!=2:
                assert character(delta,p)==1
                counts['odd reduced output prime occurrences'] += 1
        for p in factors(s):
            if p!=2 and character(delta,p)!=1:
                assert g%p==0
                counts['nonsplit internal prime occurrences']+=1
        c = sc = 1
        for q,a in bases.items():
            c *= q**a
            sc *= (q**(a+1)-1)//(q-1)
            if sc>=2*c:
                break
        assert 2*c<=sc<=3*c
        counts['proper first prefix'] += (c<n)
        for ell in (3,5,7,11,13,17,19,23,29,31):
            if ell>q or c%ell==0 or character(delta,ell)==1:
                continue
            for p,a in bases.items():
                if p>q:break
                if p%ell==1:
                    continue
                assert pow(p,a+1,ell)!=1
                counts['external local prime-power checks']+=1
    assert discriminant(945,30)==-7 and gcd(945,1920)==15
    assert character(-7,3)==character(-7,5)==-1
    print('All odd N from 3 through',BOUND)
    for key,value in sorted(counts.items()):
        print(key,value)

if __name__ == '__main__':
    main()

"""Direct divisor-list, modular-root, and fixed-kernel controls."""
from math import gcd, isqrt, prod


def factors(n):
    result = {}
    p = 2
    while p*p <= n:
        while n%p == 0:
            result[p] = result.get(p,0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n>1:
        result[n] = 1
    return result


def sigma(n):
    return prod((p**(a+1)-1)//(p-1) for p,a in factors(n).items())


def divisors(n):
    return sorted(d for k in range(1,isqrt(n)+1) if n%k==0
                  for d in ((k,) if k*k==n else (k,n//k)))


def prefix_guard(u):
    previous = 1
    threshold = 1
    for p,k in sorted(factors(u).items()):
        threshold = max(threshold,(p+previous**2-1)//previous**2)
        previous *= p**k
    return threshold


def complete_part(d, u, r):
    e = prod(p**k for p,k in factors(u).items() if d%p==0)
    r_e = prod(p for p in factors(r) if d%p==0)
    return e, r_e


def main():
    tested = 0
    repeated = 0
    for u in range(3,40001,2):
        fs = factors(u)
        if max(fs)**5 > u**3:
            continue
        limit = prefix_guard(u)
        ds = divisors(u)
        assert all(b**5 <= a**5 * limit**3 * u for a,b in zip(ds,ds[1:]))
        d = max(t for t in ds if t**15 <= u**7)
        assert d**15*limit**9 >= u**4
        tested += 1
        repeated += any(e>1 for e in fs.values())
    print('all odd roots <=40000 with maximal prime to fifth <= root cubed',tested,'with repetitions',repeated)

    hits = []
    for r in (3,5,7,11):
        for u in range(15,1000,2):
            if gcd(r,u)==1 or max(factors(u))**5 > u**3:
                continue
            n = r*u*u
            sig = sigma(n)
            if gcd(n,sig)!=1:
                continue
            a = pow(sig,-1,n)
            b = (a*sig-1)//n
            if a<2 or b<=a:
                continue
            d = max(t for t in divisors(u) if t**15<=u**7)
            e, r_e = complete_part(d,u,r)
            if r_e==1 or d==e:
                continue
            m = sigma(r_e*e**2)
            assert a*sig==b*n+1 and sig%m==0 and gcd(b*r*e*e,m)==1
            assert (b*r*e**2*(u//e)**2+1)%m==0
            hits.append((r,u,d,e,r_e,m))
            break
    assert len(hits)>=2
    print('actual synthetic unit-shift tests with shared kernel base and nonunitary d',hits)


if __name__ == '__main__':
    main()

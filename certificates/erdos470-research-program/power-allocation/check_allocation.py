"""Direct divisor-sum controls, including unequal nontrivial bases."""
from collections import Counter
from math import gcd, prod


def factor(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = 1
    return result


def prime_part(n, p):
    while n % p == 0:
        n //= p
    return n


def main():
    counts = Counter()
    for u in range(2, 61):
        for v in range(1, u):
            if gcd(u, v) > 1 or (u-v) % 2 == 0:
                continue
            for exponent in range(3, 25):
                n = u**exponent - v**exponent
                if n > 3_000_000_000:
                    break
                fac = factor(n)
                if any(e != 1 for e in fac.values()):
                    continue
                sigma = prod(p+1 for p in fac)
                for r, power in factor(exponent).items():
                    if r == 2 and power == 1:
                        continue
                    j = exponent // (r**power if r > 2 else 2**(power-1))
                    b = u**j-v**j
                    c = n//b
                    assert b*c == n and gcd(b,c) == 1
                    left = prime_part(sigma,r)
                    if r == 2:
                        assert (2*left)**4 > u**(3*(exponent-j))
                        assert all(c%p or p%4 == 1 for p in fac)
                    else:
                        assert left > u**(exponent-j)
                        assert all((p+1)%r or b%p == 0 for p in fac)
                    counts[r, v != 1] += 1
    assert sum(counts.values()) > 200 and counts[3,True] > 0 and counts[2,True] > 0
    print("conditions tested, grouped by (prime, V>1)", sorted(counts.items()))
    print("total", sum(counts.values()))


if __name__ == "__main__":
    main()

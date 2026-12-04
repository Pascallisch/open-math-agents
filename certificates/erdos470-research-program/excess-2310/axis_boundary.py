"""Compare exact finite carries, direct divisor sums, and the last weird exponent."""
from collections import deque
from math import gcd, isqrt


def divisors(n):
    small = [j for j in range(1, isqrt(n)+1) if n % j == 0]
    return small + [n//j for j in reversed(small) if j*j != n]


def sums(ds):
    value = 1
    for d in ds:
        value |= value << d
    return value


def is_semiperfect(n):
    return bool(sums(divisors(n)[:-1]) & (1 << n))


def first_semiperfect(h, p):
    ds = divisors(h)
    cap = (sum(ds)-1)//(p-1)
    full, proper = sums(ds), sums(ds[:-1])
    start = {h-v for v in range(min(h,proper.bit_length()-1)+1)
             if proper >> v & 1 and h-v <= cap}
    visit = deque((k,0) for k in start)
    seen = set(start)
    while visit:
        k, length = visit.popleft()
        if not k:
            return length
        for y in range(max(0,p*k-sum(ds)),min(cap,p*k)+1):
            if y not in seen and full >> (p*k-y) & 1:
                seen.add(y)
                visit.append((y,length+1))
    return None


def audit():
    checked = 0
    examples = []
    for h in range(1,351,2):
        ds = divisors(h)
        for p in (2,3,5,7):
            if gcd(h,p)>1 or (h>1 and ds[1]<p):
                continue
            b = first_semiperfect(h,p)
            sat_abundant = sum(ds)*p > 2*h*(p-1)
            if sat_abundant:
                assert b is not None and b <= (sum(ds)-1)//(p-1)
            n=h
            while n<=30000:
                quotient = n // h
                exponent = 0
                while quotient > 1:
                    quotient //= p
                    exponent += 1
                yes=is_semiperfect(n)
                assert yes == (b is not None and exponent>=b)
                checked+=1
                if sum(divisors(n))>2*n and not yes:
                    assert sat_abundant and exponent<b
                    if b==exponent+1:
                        proper=sums(divisors(n)[:-1]); digits=sums(ds)
                        ks=[k for k in range(1,min(n,sum(ds)//p)+1)
                            if digits>>(p*k)&1 and proper>>(n-k)&1]
                        assert ks
                        examples.append((n,p,min(ks)))
                n*=p
    assert any(n == 70 and p == 2 for n, p, k in examples)
    for h,expected in [(35,3),(175,2),(245,2),(275,3),(325,5)]:
        b=first_semiperfect(h,3)
        assert b==expected and is_semiperfect(h*3**b)
        assert all(not is_semiperfect(h*3**e) for e in range(b))
    print("direct comparisons",checked,"last-weird controls",examples)


if __name__=="__main__":
    audit()

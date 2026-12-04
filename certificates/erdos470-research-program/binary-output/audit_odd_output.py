"""Independently audit the square threshold and the congruences in the odd-output height proof."""
from collections import Counter
from fractions import Fraction
from heapq import heappop, heappush
from math import isqrt, prod


def primes_through(n):
    return [p for p in range(2, n+1) if all(p % k for k in range(2, isqrt(p)+1))]


def phi(p, length):
    return sum(p**i for i in range(length))


def scan_values(l, ceiling, outputs):
    """Ordered multiplication by permitted output primes. Test roots by bisection of Phi."""
    cutoff = phi(ceiling, l)
    heap, seen = [1], {1}
    allowed = [q for q in outputs if q == l or q % l == 1]
    possible = set()
    while heap:
        value = heappop(heap)
        for q in allowed:
            if q == l and value % l == 0:
                continue
            child = value*q
            if child <= cutoff and child not in seen:
                seen.add(child)
                heappush(heap, child)
        low, high = 3, ceiling
        while low <= high:
            mid = (low + high) // 2
            step = phi(mid, l)
            if step == value:
                if mid % 2 and all(mid % k for k in range(3, isqrt(mid)+1, 2)):
                    possible.add(mid)
                break
            if step < value:
                low = mid+1
            else:
                high = mid-1
    return len(seen), possible


def square_threshold():
    outputs = primes_through(29)
    lengths = [n for n in range(3, 30, 2) if any((q-1) % n == 0 for q in outputs)]
    lengths_prime = [l for l in lengths if l in outputs]
    assert lengths == [3, 5, 7, 9, 11]
    assert len(lengths_prime) == 4
    inputs = set()
    for l in lengths_prime:
        assert len([q for q in outputs if q % l == 1]) <= 3
        count, bases = scan_values(l, 10**14, outputs)
        print('odd length prime', l, 'tested smooth values', count, 'prime roots', sorted(bases))
        inputs.update(bases)
    factors = {}
    for p in sorted(inputs):
        for length in lengths:
            rest = phi(p,length)
            for q in outputs:
                while rest % q == 0:
                    rest //= q
            if rest == 1:
                factors[p] = length-1
    assert factors == {3:4, 7:2, 11:2, 653:2}
    small_index = prod(Fraction(phi(p,e+1),p**e) for p,e in factors.items())
    assert 11**20 < 7*10**20
    tail_log = Fraction(4 * len(lengths_prime) * 2 * 11**3,10**7)
    index = small_index / (1-tail_log)
    assert index < Fraction(1921166,10**6) < 2
    n = 11025
    sigma = sum(d for d in range(1,n+1) if n % d == 0)
    assert sigma > 2*n and sigma == 3*13*19*31
    print('allowed exponents', factors, 'finite index', small_index, 'log tail', tail_log)
    print('total index upper bound', index, 'sharp abundant square', n, 'sigma', sigma)


def height_identities(bound):
    """Check the exact modular identities on actual odd abundant numbers including positive excess."""
    smallest = list(range(2*bound+1))
    for p in range(2,isqrt(2*bound)+1):
        if smallest[p] == p:
            for k in range(p*p,2*bound+1,p):
                if smallest[k] == k:
                    smallest[k] = p

    def factors(n):
        result = {}
        while n > 1:
            if n < len(smallest):
                p = smallest[n]
            else:
                p = next((d for d in range(2,isqrt(n)+1) if n % d == 0), n)
            e = 0
            while n % p == 0:
                e += 1
                n //= p
            result[p] = e
        return result

    def val(n,l):
        e = 0
        while n % l == 0:
            e += 1
            n //= l
        return e

    counter = Counter()
    for n in range(3,bound+1,2):
        fs = factors(n)
        sigma = prod(phi(p,e+1) for p,e in fs.items())
        excess = sigma - 2*n
        if excess <= 0:
            continue
        counter['abundant'] += 1
        for l, j in factors(sigma).items():
            if l == 2:
                continue
            v = val(excess,l)
            if j <= v:
                continue
            c = excess // l**v
            s = sigma // l**j
            jp = j-v
            for p,e in fs.items():
                f = phi(p,e+1)
                a = val(f,l)
                if not a:
                    continue
                d = f // l**a
                if e >= 4*l:
                    assert l**a <= p**(e//2) or l**(2*a) <= p**e
                    counter['high'] += 1
                    continue
                # Choose the pair with smallest remainder. Rational arithmetic avoids ties.
                choices = [(abs(m*jp-k*a),m,k) for m in range(1,2*e+1)
                           for k in {m*jp//a,(m*jp+a-1)//a}]
                error, m, k = min(choices)
                assert error*(2*e) <= a
                t = m*jp-k*a
                z = l**max(t,0)*s**m - l**max(-t,0)*c**m*d**k
                assert z % p == 0
                if z:
                    counter['nonzero congruences'] += 1
                    continue
                assert t == 0 and sigma % excess == 0 and jp*m == k*a
                x = sigma // excess
                assert x**m == f**k and (excess*jp) % p**(e-1) == 0
                if (x-1)%p == 0:
                    assert val(x-1,p) == 1+val(jp,p)-val(a,p)
                counter['exact equalities'] += 1
    print('odd-prime congruence controls for odd n through', bound, dict(counter))


if __name__ == '__main__':
    square_threshold()
    height_identities(120000)

"""All-height, exact continued-fraction check. Python standard library only."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm
import json


def factors(number):
    parts = Counter()
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            parts[divisor] += 1
            number //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if number > 1:
        parts[number] += 1
    return parts


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def split(a, p):
    return pow(a % p, (p - 1) // 2, p) == 1


def orbit_starts(t):
    root = isqrt(t)
    shift, denom, digit = 0, 1, root
    periodic = []
    while True:
        shift = denom * digit - shift
        assert (t - shift * shift) % denom == 0
        denom = (t - shift * shift) // denom
        digit = (root + shift) // denom
        periodic.append(digit)
        if digit == 2 * root:
            break
    def convergents(digits):
        old, recent = (0, 1), (1, 0)
        output = []
        for a in digits:
            old, recent = recent, (a * recent[0] + old[0], a * recent[1] + old[1])
            output.append(recent)
        return output

    def norm(pair):
        p, q = pair
        return p * p - t * q * q
    terms = convergents([root] + periodic * 2)
    width = len(periodic) if norm(terms[len(periodic) - 1]) == 1 else 2 * len(periodic)
    a, b = terms[width - 1]
    assert norm((a, b)) == 1 and terms[width] == (a * root + t * b, a + b * root)
    return (a, b), [(idx, *pq) for idx, pq in enumerate(terms[:width]) if norm(pq) == 5]


def predicates(t):
    yield 12, lambda u, x: u == 0
    for p, e in factors(t + 1).items():
        m = p ** e
        yield m, lambda u, x, m=m: (6*u*u - 8*u - 12) % m == 0
    yield 5, lambda u, x: u % 5 != 0
    for p in range(3, 302, 2):
        if prime(p):
            yield p, lambda u, x, p=p: all(z % p for z in (u+2, u+1, 3*u+5))
    for p in range(7, 102, 2):
        if prime(p) and p != t and p % 5 in (1, 4):
            if any(s != 11 and not split(22, s) for s in factors(p*p+p+1)):
                yield p*p, lambda u, x, p=p: x % p != 0 or x % (p*p) == 0


def local(t, unit, start, modulus, condition):
    a, b = (c % modulus for c in unit)
    u, x = origin = tuple(c % modulus for c in start)
    period = 0
    good = []
    while True:
        if condition(u, x):
            good.append(period)
        u, x = ((a*u+t*b*x) % modulus, (b*u+a*x) % modulus)
        period += 1
        if (u, x) == origin:
            return period, good


def verify_orbit(t, unit, start):
    bound = 720720
    current_modulus, possible = 1, [0]
    used = []
    for m, predicate in predicates(t):
        period, good = local(t, unit, start, m, predicate)
        step = gcd(period, bound)
        allowed = {a % step for a in good}
        if len(allowed) == step:
            continue
        next_modulus = lcm(current_modulus, step)
        possible = [k for j in possible for k in range(j, next_modulus, current_modulus)
                    if k % step in allowed]
        current_modulus = next_modulus
        used.append((m, period, step, len(possible)))
        if not possible:
            break
    assert not possible, (t, start, possible[:3])
    return used


def height():
    primes = [i for i in range(7, 25000, 2) if i % 5 in (1, 4) and prime(i)]
    ratio = Fraction(1)
    bounds = []
    for threshold in (Fraction(7, 4), 2 - Fraction(1, 4*10**467)):
        base = 1
        ratio = Fraction(1)
        for rank, p in enumerate(primes, 1):
            ratio *= Fraction(p, p-1)
            if ratio > threshold:
                lower = base*base*p
                break
            base *= p
        else:
            raise AssertionError('insufficient prime list')
        vmin = (isqrt(lower+4) + 12)//12
        assert (12*(vmin-1))**2 < lower+5 <= (12*vmin)**2
        bounds.append((rank, p, len(str(lower)), len(str(vmin)), len(str(3*lower*lower))))
    assert bounds[0][3] >= 468
    return bounds


def main():
    import sys
    sys.set_int_max_str_digits(100000)
    # Direct small controls validate both norm-5 branches and modular-orbit orientation.
    eps, starts = orbit_starts(19)
    assert eps == (170, 39) and (9, 2) in [pair[1:] for pair in starts]
    _, reference = orbit_starts(19)
    observed = set()
    for _, u, x in reference:
        while x <= 50000:
            observed.add((u, x))
            u, x = 170*u + 19*39*x, 39*u + 170*x
    direct = {(isqrt(19*x*x+5),x) for x in range(1,50001)
              if isqrt(19*x*x+5)**2 == 19*x*x+5}
    assert direct == observed and len(direct) >= 3
    ts = [t for t in range(91, 20001, 120) if prime(t)
          and all(p != 11 and split(2,p) and split(11,p) for p in factors(t+1) if p>2)]
    results = []
    for t in ts:
        unit, starts = orbit_starts(t)
        rows = [(j, verify_orbit(t,unit,(u,x))) for j,u,x in starts]
        results.append(dict(t=t,orbits=rows))
    print(json.dumps(dict(height=height(),eligible=ts,orbit_count=sum(len(r['orbits']) for r in results),
                          rows=results), indent=1))


if __name__ == '__main__':
    main()

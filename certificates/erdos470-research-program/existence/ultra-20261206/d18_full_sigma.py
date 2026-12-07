"""Independent exact σ calculation on a progression in V, without the auxiliary excess."""
from collections import Counter
from math import gcd, isqrt
import json


def primes(limit):
    table = bytearray([1]) * (limit+1)
    if limit >= 1:
        table[:2] = bytes(2)
    for i in range(2, isqrt(limit)+1):
        if table[i]:
            table[i*i::i] = bytes((limit-i*i)//i+1)
    return (i for i in range(2, limit+1) if table[i])


def sigma_progression(first, step, count):
    unfactored = [first + j*step for j in range(count)]
    sigma = [1] * count
    for p in primes(isqrt(unfactored[-1])):
        if step % p == 0:
            if first % p:
                continue
            start, advance = 0, 1
        else:
            start, advance = (-first*pow(step, -1, p)) % p, p
        for j in range(start, count, advance):
            v = unfactored[j]
            geometric = 1
            while v % p == 0:
                v //= p
                geometric = geometric*p + 1
            unfactored[j] = v
            sigma[j] *= geometric
    for j, v in enumerate(unfactored):
        if v != 1:
            sigma[j] *= v+1
    return sigma


def scan(limit):
    results = []
    u, sum13 = 1, 1
    while u*13 <= limit//105:
        u *= 13
        sum13 = 13*sum13 + 1
        if gcd(sum13, 105) != 1:
            continue
        max_v = limit//(105*u)
        mod = 32*sum13
        coeff = 35*u
        common = gcd(coeff, mod)
        if 3 % common:
            continue
        step = mod//common
        first = ((3//common)*pow(coeff//common, -1, step)) % step
        if first == 0:
            first = step
        if first > max_v:
            continue
        count = 1 + (max_v-first)//step
        hits, coprime, upper, lower, checksum = [], 0, 0, 0, 0
        for j, value in enumerate(sigma_progression(first, step, count)):
            v = first + j*step
            checksum = (checksum + (2*j+1)*value) % (2**61-1)
            if gcd(v, 1365) != 1:
                continue
            coprime += 1
            difference = mod*value - coeff*v + 3
            if difference > 0:
                upper += 1
            elif difference < 0:
                lower += 1
            else:
                hits.append(v)
        results.append(dict(u=u, first=first, step=step, count=count, coprime=coprime,
                            above=upper, below=lower, hits=hits, checksum=checksum))
    return results


if __name__ == '__main__':
    # A deliberately non-coprime progression checks the whole-column branch.
    def literal(n):
        return sum(i for i in range(1, n+1) if n % i == 0)
    assert sigma_progression(5, 15, 150) == [literal(5+15*j) for j in range(150)]
    print(json.dumps(scan(10**18), indent=2))

from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


count, checked = 0, 0
profiles = set()
for l in filter(prime, range(17, 300)):
    squares = {i * i % l for i in range(1, l)}
    e = int(l % 8 in (3, 5))
    c = int(l % 3 == 1)
    assert e == (2 not in squares)
    roots = {p for p in range(l) if (p * p + p + 1) % l == 0}
    assert len(roots) == 2 * c
    brute = sum(
        q == 0 or p == 0 or (q == l - 1 and 2 not in squares)
        or (p in roots and (-2 * q) % l not in squares)
        for q in range(l)
        for p in range(l)
    )
    assert brute == 2 * l - 1 + e * (l - 1) + c * (l - 1 - 2 * e)
    profiles.add((e, c))
    count += 1
    checked += l * l
assert profiles == {(0, 0), (0, 1), (1, 0), (1, 1)}
print(f"{count} sieving primes, {checked} local pairs, all four profiles verified")

"""Director's independent subset-sum check of Team Existence's excess-22 criterion."""

from itertools import combinations, product
from math import lcm, prod


def check():
    small = tuple(range(1, 23, 2))
    sums = [s for k in (2, 4) for s in combinations(small, k) if sum(s) == 22]
    assert 1 + 3 + 5 + 7 + 9 + 11 > 22
    must_divide = {lcm(*s) for s in sums}
    minimal = sorted(
        d for d in must_divide if all(d % t for t in must_divide if t != d)
    )
    assert minimal == [21, 57, 85, 117, 195]
    primes = (3, 5, 7, 11, 13, 17, 19)
    patterns = 0
    for exps in product(range(3), *(range(2) for _ in primes[1:])):
        h = prod(p**e for p, e in zip(primes, exps))
        bits = 1
        for t in small:
            if h % t == 0:
                bits |= bits << t
        assert bool((bits >> 22) & 1) == any(h % d == 0 for d in minimal)
        if h % 15 == 0:
            assert bool((bits >> 22) & 1) == any(h % p == 0 for p in (7, 13, 17, 19))
        patterns += 1
    assert patterns == 192
    assert all(
        sum(d for d in range(1, n + 1) if n % d == 0) != 2 * n + 22 for n in small
    )
    core = 3**4 * 5**2 * 11**2
    excess = 121 * 31 * 133 - 2 * core
    assert excess == 8833 and (1 + 3 + 9 + 27) % 5 == 0
    print(
        "excess 22:",
        len(sums),
        "odd partitions into distinct parts;",
        patterns,
        "divisibility patterns;",
        minimal,
    )
    print("3^4 5^2 11^2 has excess", excess)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check()

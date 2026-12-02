"""Verify resultant factorizations for the first prime of a mixed tail."""
import argparse
import json
import subprocess
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path


def verify(data_file):
    data = json.loads(Path(data_file).read_text())
    proofs = {p: (w, factors) for p, w, factors in data['prime_proofs']}

    @lru_cache(None)
    def verify_prime(p):
        if p < 10**6:
            assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
            return
        witness, factors = proofs[p]
        assert all(1 < q < p for q in factors) and prod(factors) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q in set(factors):
            verify_prime(q)
            assert pow(witness, (p - 1) // q, p) != 1

    base = 139013220150805
    base_sigma = 278026164633600
    assert 256 * base * base_sigma**4 // (2 * base - base_sigma + 10)**4 > 368 * 10**38
    tested = set()
    divisor_checks = 0
    for p, factors, deficit_factors in data['resultants']:
        assert p not in tested
        tested.add(p)
        a = base * p // 5
        s = base_sigma * (p + 1) // 10
        d = a - s
        assert d > 0 and gcd(a, s) == 1
        h = s * a
        resultant = (h - d)**2 - s * h
        assert prod(factors) == resultant and prod(deficit_factors) == d
        divisors = [1]
        for q, exponent in Counter(factors + deficit_factors).items():
            verify_prime(q)
            divisors = [v * q**j for v in divisors for j in range(exponent + 1)]

        for v in divisors:
            # v = d*t²-s*(t+1) must be positive and must divide d*resultant.
            radicand = s*s + 4*d*(s + v)
            square = isqrt(radicand)
            if square*square != radicand:
                continue
            t, remainder = divmod(s + square, 2*d)
            if remainder or t <= p:
                continue
            assert d*t*t - s*(t + 1) == v
            u, remainder = divmod(s*(t*t + t + 1) - 1, v)
            assert remainder or u <= p or t == u, (p, t, u)
        divisor_checks += len(divisors)

    lower = 1008563
    eligible = {p for p in range(lower, 1010000, 2)
                if all(p % q for q in range(3, isqrt(p) + 1, 2))
                and gcd(base*p//5, base_sigma*(p + 1)//10) == 1}
    assert tested <= eligible and len(eligible) == 59
    direct = sorted(eligible - tested)
    assert direct == [1008659, 1009361, 1009369, 1009439, 1009531,
                      1009643, 1009669, 1009741, 1009951]
    assert len(tested) == 50 and divisor_checks == 7620
    return tested, direct, divisor_checks


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--direct', type=Path, default=Path(__file__).with_name('check_mixed_low'),
                        help='compiled direct checker for the nine remaining first primes')
    args = parser.parse_args()
    path = Path(__file__).with_name('mixed-low-factors.json')
    tested, direct, divisor_checks = verify(path)
    print('Resultant-certified first primes', len(tested), 'divisor checks', divisor_checks)
    if direct:
        print('First primes requiring the separate direct calculation', direct, flush=True)
        for p in direct:
            subprocess.run([str(args.direct.resolve()), str(p)], check=True)
        print('All 59 eligible first primes excluded')

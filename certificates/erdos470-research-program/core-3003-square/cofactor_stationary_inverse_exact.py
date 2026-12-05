"""Independent exact-rational rolling replay, including the actual square equation."""
import gzip
import json
from math import isqrt, prod
from pathlib import Path
from cofactor_pair_window import primes


V = 3003**2
K = 22021
X = K + 1
trial = primes(2, 250000)


def prime(n):
    assert isqrt(n) <= trial[-1]
    for t in trial:
        if t*t > n:
            return True
        if n % t == 0:
            return n == t
    return True


def main():
    with gzip.open(Path(__file__).with_name('cofactor-stationary-inputs-10m.jsonl.gz'), 'rt') as source:
        rows = [json.loads(line) for line in source]
    rows = [(t, [l for l, _ in card]) for t, card in rows if isinstance(card, list)]
    n = len(rows)
    lower_stop = upper_stop = 0
    rad = phi_rad = square = sigma_square = 1
    other_square = other_sigma = 1
    below = above = relevant = integers = prime_count = 0
    actual_prime_quotients = divisible_remainders = 0
    survivors = []
    actual_squares = []
    widest = largest = 0
    for i in range(n):
        while lower_stop < n and (X*phi_rad - K*rad) * (V + 1) > X*phi_rad:
            t = rows[lower_stop][0]
            rad *= t
            phi_rad *= t - 1
            square *= t*t
            sigma_square *= t*t + t + 1
            lower_stop += 1
        while upper_stop < n and X*other_square > K*other_sigma:
            t = rows[upper_stop][0]
            other_square *= t*t
            other_sigma *= t*t + t + 1
            upper_stop += 1
        start = lower_stop + ((X*phi_rad - K*rad)*(V + 1) > X*phi_rad)
        end = upper_stop + (X*other_square > K*other_sigma)
        below += start - i - 1
        above += n + 1 - end
        p, f, c, s = rad, phi_rad, square, sigma_square
        for stop in range(start, end):
            if stop > start:
                t = rows[stop-1][0]
                p *= t
                f *= t-1
                c *= t*t
                s *= t*t+t+1
            a = X*c-K*s
            assert X*f-K*p > 0 and a > 1
            q0 = X*c//a
            lo = max(V+1, q0)
            hi = X*f//(X*f-K*p)
            relevant += 1
            integers += hi-lo+1
            largest = max(largest, hi)
            widest = max(widest, hi-lo+1)
            for q in range(lo | 1, hi+1, 2):
                if not prime(q):
                    continue
                prime_count += 1
                outputs = {l for _, factors in rows[i:stop] for l in factors}
                exponents = [e for e in range(3) if all(
                    q % l and pow((X*c*pow(q,e,l)) % l, (l-1)//3, l) == 1
                    for l in sorted(outputs))]
                if exponents:
                    survivors.append((i,stop,q,exponents))
                if q == q0:
                    actual_prime_quotients += 1
                    residual = X*c-a*q
                    if residual and (a-1) % residual == 0:
                        divisible_remainders += 1
                        value = (a-1)//residual
                        geometric = 1
                        e = 1
                        while geometric < value:
                            geometric = q*geometric+1
                            e += 1
                        if geometric == value and e%2 == 0:
                            actual_squares.append((i,stop,q,e))
        t = rows[i][0]
        rad //= t
        phi_rad //= t-1
        square //= t*t
        sigma_square //= t*t+t+1
        other_square //= t*t
        other_sigma //= t*t+t+1
    assert below + above + relevant == n*(n+1)//2
    print(json.dumps(dict(eligible=n,below=below,above=above,relevant=relevant,
                          integers=integers,prime_pairs=prime_count,widest=widest,largest=largest,
                          cubic_survivors=survivors,actual_prime_quotients=actual_prime_quotients,
                          divisible_remainders=divisible_remainders,actual_squares=actual_squares),
                     separators=(',', ':')))


if __name__ == '__main__':
    main()

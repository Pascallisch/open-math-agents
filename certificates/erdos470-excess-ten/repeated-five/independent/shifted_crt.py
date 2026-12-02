"""Check the repeated-five, squarefree-cofactor excess-ten equation at a given width."""
from collections import Counter
from functools import lru_cache
from itertools import count
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

pole_pairs = run_path(str(Path(__file__).with_name('pole_certificate.py')))['pole']


@lru_cache(maxsize=None)
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def compatible(m, s, p):
    return s % p != 0 and gcd(m, p + 1) == 1 and s*(p + 1) % 25 != 0


def free_pair_cap(m, s, previous):
    """Bound the exponent's power X before choosing either of the last two primes."""
    c = 5*s
    d = 8*m - c
    first = previous + 2
    last = (16*m - 1) // d
    if first > last:
        return None
    small_primes = SMALL_PRIMES
    def possible(p):
        return all(p == r or p % r for r in small_primes) and compatible(m, s, p)

    below = min(last, (c - 1) // d)
    if below % 2 == 0:
        below -= 1
    while below >= first and not possible(below):
        below -= 2
    bound = (s*(below + 1) - 1) // (c - d*below) if below >= first else 0

    above = max(first, c//d + 1) | 1
    while above <= last and not possible(above):
        above += 2
    if above <= last:
        denominator = d*above - c
        max_q = (c*(above + 1) - 1) // denominator
        max_successors = ((d + c)*above*(above + 1) - 8*(above + 1)) // denominator
        if max_q > above:
            bound = max(bound, (s*max_successors + 40) // 8)
    return bound


def tail_progression(m, s, power, minimum):
    """Return the first admissible L, the exclusive upper endpoint and the step."""
    A = (5*power - 1)*s
    B = 8*m*power
    D = B - A
    max_product = ((B*minimum - 40)*(minimum + 1)) // (D*minimum - A)
    upper = (s*max_product + 40) // (8*power)
    low = (m*minimum*(minimum + 2) + 25 + 5*power - 2) // (5*power - 1)
    if low > upper:
        return None
    g = gcd(2*power, s)
    assert 10 % g == 0
    t = s // g
    assert gcd(m, t) == 1
    rm = (25*pow(5*power - 1, -1, m)) % m
    rt = ((10//g)*pow(2*power//g, -1, t)) % t if t > 1 else 0
    residue = rm + m*((rt-rm)*pow(m, -1, t) % t) if t > 1 else rm
    step = m*t
    return low + (residue - low) % step, upper + 1, step


def free_candidates(m, s, previous, left):
    """Generate next primes until even the optimistic ordered continuation fails."""
    stream = (p for p in count(previous + 2, 2) if prime(p) and compatible(m, s, p))
    pool = []
    def get(index):
        while index >= len(pool):
            pool.append(next(stream))
        return pool[index]
    i = 0
    while True:
        p = get(i)
        numerator, denominator = 5*s, 8*m
        used_five = s % 5 == 0
        retained = 0
        j = i
        while retained < left:
            q = get(j)
            j += 1
            if (q + 1) % 5 == 0:
                if used_five:
                    continue
                used_five = True
            numerator *= q + 1
            denominator *= q
            retained += 1
        if numerator <= denominator:
            return
        yield p
        i += 1


SMALL_PRIMES = tuple(p for p in range(3, 128, 2) if prime(p))


def run(width, fixed_through=None):
    assert width >= 3
    free_counts = Counter()
    fixed_depth = Counter()
    tail_counts = Counter()
    candidates = []

    def fixed(m, s, chosen, left, power):
        fixed_depth[left] += 1
        last = chosen[-1] if chosen else 5
        A = (5*power - 1)*s
        B = 8*m*power
        D = B - A
        assert D > 0
        if gcd(5*power - 1, m) > 1 or 40 % gcd(B, A*(1 << left)):
            return
        if left == 1:
            q, rem = divmod(A - 40, D)
            if not rem and q > last:
                candidates.append((power, chosen, (q,)))
            return
        low = max(last + 2, A//D + 1) | 1
        high = (left*B - 1) // D
        if left > 2 and fixed_through is not None:
            def eligible(p):
                return (prime(p) and s % p and gcd(m, p + 1) == 1
                        and 40 % gcd(B*p, A*(p + 1)*(1 << (left - 1))) == 0)
            stream = (p for p in count(low, 2) if eligible(p))
            window = [next(stream) for _ in range(left)]
            while window[0] <= high:
                numerator, denominator = A, B
                for p in window:
                    numerator *= p + 1
                    denominator *= p
                if numerator <= denominator:
                    return
                p = window[0]
                fixed(m*p, s*(p + 1), chosen + (p,), left - 1, power)
                window = window[1:] + [next(stream)]
            return
        if left > 2:
            for p in range(low, high + 1, 2):
                if A*(p + 1)**left <= B*p**left:
                    break
                if prime(p) and compatible(m, s, p):
                    fixed(m*p, s*(p + 1), chosen + (p,), left - 1, power)
            return
        if low > high:
            return
        interval = tail_progression(m, s, power, low)
        if interval is None:
            return
        first, after, step = interval
        tail_counts['CRT progressions'] += 1
        if first < after and (after - 1 - first)//step >= 10000:
            g = gcd(A, D)
            for p, q in pole_pairs(A//g, D//g, 40//g):
                if low <= p < q:
                    candidates.append((power, chosen, (p,q)))
            tail_counts['certified exceptional intervals'] += 1
            return
        for L in range(first, after, step):
            tail_counts['individual L'] += 1
            product = ((5*power - 1)*L - 25) // m
            successors = 8*(power*L - 5) // s
            assert m*product == (5*power - 1)*L - 25
            assert s*successors == 8*(power*L - 5)
            total = successors - product - 1
            discriminant = total*total - 4*product
            if total <= 0 or discriminant < 0:
                continue
            root = isqrt(discriminant)
            if root*root != discriminant or (total - root) % 2:
                continue
            p = (total - root)//2
            q = total - p
            if low <= p < q:
                candidates.append((power, chosen, (p,q)))

    def free(m, s, chosen, left):
        free_counts['prefixes'] += 1
        d = 8*m - 5*s
        last = chosen[-1] if chosen else 5
        if d < 0:
            free_counts['saturated proper prefixes'] += 1
            upper = (s - 1)//(-d)
        elif left == 2:
            assert d > 0
            upper = free_pair_cap(m, s, last)
            if upper is None:
                return
            free_counts['last-pair windows'] += 1
        else:
            assert d > 0
            for p in free_candidates(m, s, last, left):
                free(m*p, s*(p + 1), chosen + (p,), left - 1)
            return
        power = 25
        while power <= upper:
            fixed(m, s, chosen, left, power)
            power *= 5

    if fixed_through is None:
        free(1, 1, (), width)
    else:
        for exponent in range(2, fixed_through + 1):
            fixed(1, 1, (), width, 5**exponent)
            print('finished exponent', exponent, 'cumulative terminal counts', dict(tail_counts), flush=True)
    print('width', width, 'free', dict(free_counts), 'fixed', dict(sorted(fixed_depth.items())),
          'terminal', dict(tail_counts), 'ordered integer completions', candidates, flush=True)
    assert not candidates


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('width', nargs='+', type=int)
    parser.add_argument('--fixed-through', type=int)
    args = parser.parse_args()
    for width in args.width:
        run(width, args.fixed_through)

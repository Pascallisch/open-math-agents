"""Verify the largest odd squarefree primitive abundant number with eight primes.

Run with Python 3.9 or later. This exact-integer audit by Codex for Pascal
Wallisch arose while reviewing Posca's eight-prime weird-number search.
The program regenerates the prefix tree and reads no search transcripts.

For a sorted prefix m write S = sigma(m) and D = 2m - S. A primitive
abundant number has deficient proper divisors. With r primes remaining,
the next r consecutive primes maximize the possible abundancy for a fixed
first prime. When even that window fails, no larger first prime can work.

With p < q left and mp deficient, abundance requires (Dp-S)q < S(p+1).
Substituting q > p gives (Dp-S)^2 < S(S+D). For real x > S/D, define
F(x) = m S x(x+1)/(Dx-S), so mpq < F(p). Its maximum on a closed
interval occurs at an endpoint: for h=S/D, x(x+1)/(x-h) equals
x+h+1+h(h+1)/(x-h), a convex function. Only a single prefix needs
the exact final integer bound for q.
"""

from functools import lru_cache
from math import isqrt, prod


FACTORS = (3, 5, 7, 11, 547, 1291, 271878149, 14783545363230719)
RECORD = prod(FACTORS)


def trial_prime(n):
    if n % 2 == 0:
        return n == 2
    return n > 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


@lru_cache(None)
def following_prime(n):
    candidate = n + 1 + n % 2
    while not trial_prime(candidate):
        candidate += 2
    return candidate


def verify_witness():
    q = FACTORS[-1]
    assert tuple(sorted(set(FACTORS))) == FACTORS
    assert all(trial_prime(p) for p in FACTORS[:-1])
    # The order of 11 modulo q is exactly q-1, proving that q is prime.
    factors_of_q_minus_one = (2, 149, 26903, 1844002997)
    assert prod(factors_of_q_minus_one) == q - 1
    assert all(trial_prime(p) for p in factors_of_q_minus_one)
    assert pow(11, q - 1, q) == 1
    for p in factors_of_q_minus_one:
        assert pow(11, (q - 1) // p, q) != 1
    s = prod(p + 1 for p in FACTORS)
    assert s - 2 * RECORD == 30
    for p in FACTORS:
        assert s // (p + 1) < 2 * (RECORD // p)
    # Each proper divisor divides some RECORD/p. All are deficient since
    # sigma(n)/n increases when a new prime is adjoined.
    witness = (3, 5, 7, 15)
    assert sum(witness) == 30 and len(set(witness)) == len(witness)
    assert all(d < RECORD and RECORD % d == 0 for d in witness)


def verify_nine_prime_example():
    # Each row proves primality by certifying order n-1, as for the record.
    # Factors larger than one million are certified by earlier rows.
    rows = (
        (134745593, 3, (2, 2, 2, 23, 31, 23623)),
        (458404507387, 3, (2, 3, 3, 3, 3, 3, 7, 134745593)),
        (14783545363230751, 3, (2, 3, 5, 5, 5, 43, 458404507387)),
        (15798970531, 2, (2, 3, 3, 5, 7, 7, 181, 19793)),
        (2148659992217, 3, (2, 2, 2, 17, 15798970531)),
        (124727275967765675923, 2, (2, 3, 3, 3, 41, 157, 167, 2148659992217)),
        (7050103661506483677897018551597, 2, (2, 2, 7, 7, 1229, 234653, 124727275967765675923)),
    )
    certified = set()
    for n, base, factors in rows:
        assert prod(factors) == n - 1
        for p in set(factors):
            assert p in certified or p < 1000000 and trial_prime(p)
            assert pow(base, (n - 1) // p, n) != 1
        assert pow(base, n - 1, n) == 1
        certified.add(n)
    primes = FACTORS[:-1] + (14783545363230751, 7050103661506483677897018551597)
    assert len(set(primes)) == 9 and all(p in certified for p in primes[-2:])
    n, s = prod(primes), prod(p + 1 for p in primes)
    assert all(s // (p + 1) < 2 * (n // p) for p in primes)
    witness = (1, 7, 547, 57435)
    assert s - 2 * n == sum(witness) == 57990
    assert all(d < n and n % d == 0 for d in witness)
    return n


def check_last_two(path, m, s):
    deficit = 2 * m - s
    low = max(path[-1] + 1, s // deficit + 1)
    high = (s + isqrt(s * (s + deficit) - 1)) // deficit

    def upper(x):
        return m * s * x * (x + 1) // (deficit * x - s)

    if low > high or max(upper(low), upper(high)) <= RECORD:
        return 0
    first = following_prime(low - 1)
    if first > high or max(upper(first), upper(high)) <= RECORD:
        return 0
    assert path + (first,) == FACTORS[:-1]
    largest_q = (s * (first + 1) - 1) // (deficit * first - s)
    assert largest_q == FACTORS[-1]
    if first < high:
        assert max(upper(first + 1), upper(high)) <= RECORD
    return 1


def visit(path=(), m=1, s=1):
    remaining = 8 - len(path)
    assert s < 2 * m
    if remaining == 2:
        return 1, check_last_two(path, m, s)
    last = path[-1] if path else 2
    window = []
    for _ in range(remaining):
        last = following_prime(last)
        window.append(last)
    leaves = exceptions = 0
    while s * prod(p + 1 for p in window) > 2 * m * prod(window):
        p = window.pop(0)
        if s * (p + 1) < 2 * m * p:
            n_leaves, n_exceptions = visit(path + (p,), m * p, s * (p + 1))
            leaves += n_leaves
            exceptions += n_exceptions
        window.append(following_prime(window[-1]))
    return leaves, exceptions


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify_witness()
    prefixes, exact_final_bounds = visit()
    assert exact_final_bounds == 1
    print(f"Six-prime prefixes checked: {prefixes}")
    print(f"Prefixes requiring an exact final-prime bound: {exact_final_bounds}")
    print(f"Maximum: {RECORD} = " + " * ".join(map(str, FACTORS)))
    print("Excess: 30 = 3 + 5 + 7 + 15")
    print(f"Nine-prime example: {verify_nine_prime_example()}")
    print("Excess: 57990 = 1 + 7 + 547 + 57435")

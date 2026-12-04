"""Enumerate odd primitive abundant integers through the first endpoint failure."""

from array import array
from fractions import Fraction
from math import isqrt


LIMIT = 3_673_845


def odd_prime_factors(limit):
    smallest = array("I", [0]) * (limit // 2 + 1)
    for prime in range(3, isqrt(limit) + 1, 2):
        if smallest[prime // 2]:
            continue
        for index in range(prime * prime // 2, len(smallest), prime):
            if not smallest[index]:
                smallest[index] = prime
    return smallest


def odd_divisor_sums(limit):
    sums = array("I", [0]) * (limit // 2 + 1)
    for divisor in range(1, limit + 1, 2):
        for index in range(divisor // 2, len(sums), divisor):
            sums[index] += divisor
    return sums


def factor(number, smallest):
    factors = []
    while number > 1:
        prime = smallest[number // 2] or number
        exponent = 0
        while number % prime == 0:
            number //= prime
            exponent += 1
        factors.append((prime, exponent))
    return factors


def divisors_up_to(factors, cutoff):
    values = [1]
    for prime, exponent in factors:
        earlier = values[:]
        power = 1
        for _ in range(exponent):
            power *= prime
            if power > cutoff:
                break
            values.extend(value * power for value in earlier if value * power <= cutoff)
    return sorted(values)


def main():
    smallest = odd_prime_factors(LIMIT)
    sums = odd_divisor_sums(LIMIT)
    primitive_count = 0
    nonnegative = []
    for n in range(3, LIMIT + 1, 2):
        if sums[n // 2] <= 2 * n:
            continue
        factors = factor(n, smallest)
        deficits = [2 * (n // p) - sums[(n // p) // 2] for p, _ in factors]
        if min(deficits) <= 0:
            continue
        primitive_count += 1
        q = factors[-1][0]
        terms = divisors_up_to(factors, q)
        difference = n // q + sum(n // t for t in terms) - 2 * n
        if difference >= 0:
            nonnegative.append((n, q, difference))
            print("n, factors, k =", n, factors, q)
            print("divisors through k =", terms)
            print("excess and deletion deficiencies =", sums[n // 2] - 2 * n, deficits)
            print("n(f_k-2), f_k-2 =", difference, Fraction(difference, n))
    print("odd primitive abundant numbers through", LIMIT, "=", primitive_count)
    print("nonnegative endpoints (n, k, numerator) =", nonnegative)
    assert primitive_count == 638 and nonnegative == [(LIMIT, 109, 20104)]

    h = 815_634_435
    seed_factors = [(p, 1) for p in (3, 5, 7, 11, 547, 1291)]
    divisors = divisors_up_to(seed_factors, h)
    deficit = 2 * h - sum(divisors)
    assert divisors[-1] == h and deficit == 6
    split = divisors.index(547) + 1
    omitted_sum = sum(divisors[:split])
    low = h // divisors[split]
    high = min(h // divisors[split - 1] - 1, (2 * h - 1) // (deficit + omitted_sum))
    permitted = [p for p in range(low + 1 + low % 2, high + 1, 2) if not smallest[p // 2]]
    assert h % divisors[split] == 0 and h % divisors[split - 1] == 0
    assert low == 706177 and high == 958442 and len(permitted) == 18493
    print("seed, deficiency, omitted sum and adjacent divisors =", h, deficit, omitted_sum, divisors[split - 1:split + 1])
    print("prime interval (low, high], count and first prime =", low, high, len(permitted), permitted[0])
    first = permitted[0]
    print("first squarefree example, n(f_k-2) =", h * first, 2 * h - first * (deficit + omitted_sum))


if __name__ == "__main__":
    main()

"""Check factor counts for weird numbers coprime to 42, with arbitrary v5."""

from collections import Counter

from check_minimum_seven import largest_abundancy, visit
from check_seven_blocks import visit_blocks


def verify(maximum):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert 6**2 < 2 * 5**2
    for total in range(3, maximum + 1):
        individual = Counter()
        visit((), 1, 1, total, individual, omit_seven=True)
        counts = Counter()
        # The exponent equal to total gives a deficient pure power of 5.
        for exponent in range(total):
            power = 5**exponent
            sigma = (5 * power - 1) // 4
            visit_blocks((5,) * exponent, power, sigma, total - exponent,
                         counts, first_prime=11, abundancy_bound=largest_abundancy)
        for key in ("prefix_certificates", "terminal_squares", "terminal_intervals",
                    "individual_excess_checks"):
            assert individual[key] == counts[key], (total, key, individual, counts)
        print(total, dict(individual), flush=True)


if __name__ == '__main__':
    verify(20)

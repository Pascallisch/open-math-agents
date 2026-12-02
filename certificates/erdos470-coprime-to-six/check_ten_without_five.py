"""Verify that every 5-free odd weird number has at least eleven prime factors."""
from collections import Counter

from check_factor_bound import visit


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    # At most two odd prime factors give abundancy no greater than (1+1/3)^2.
    assert 4**2 < 2 * 3**2
    for k in range(3, 11):
        counts = Counter()
        visit((), 1, 1, k, counts, first_prime=3, excluded_prime=5)
        print(k, dict(counts), flush=True)

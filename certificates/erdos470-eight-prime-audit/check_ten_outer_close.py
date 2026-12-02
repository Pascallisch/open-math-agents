"""Verify the coefficient-interval proof for close triples at the deficit-six prefix."""

from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

m = 815634435
s = 2 * m - 6
T = m - 6
low = m - 10
high = (4 * m) // 3
c = (m + 11) // 12
x_min = m - 4
y_min = m + 26
y_max = 3 * m // 2
z_max = high + 10
max_margin = 3 + high * c + 30


def cannot_be_abundant(primes):
    return s * prod(p + 1 for p in primes) <= 2 * m * prod(primes)


def check_scalar_bounds():
    # The core profile and the lower prime bounds are verified in check_ten_outer_wide.py.
    assert cannot_be_abundant([high + 1] * 4)
    assert cannot_be_abundant([x_min] + [y_max + 1] * 3)
    assert cannot_be_abundant([x_min, y_min, y_min, m*m])
    assert 6 <= c <= T and T - 5 >= 10
    assert T - 5 + 6 * (c - 6) >= z_max
    assert max_margin < 3*m*m
    # y times the core profile extends the seed interval.
    assert 2*y_max <= T*(1 + 2*x_min) - 2*max_margin + 1
    # 2xy-T(x+2y) increases in x and y on the permitted rectangle.
    assert x_min > T and 2*y_min > T
    assert 2*high*y_max <= T*(1 + high + 2*y_max) - 2*max_margin + 1
    # xyP then controls the remaining two pair layers.
    assert T*x_min >= 2*z_max
    # T times the sum of the first three reciprocals exceeds 2.
    assert 9*T >= 8*m
    # The completed three-prime template has ordering gap at most 2z.
    product_min = (1 + x_min) * (1 + y_min)**2
    assert 2*z_max*m*m <= T*product_min - 2*max_margin + 1
    assert (1 + y_min)*T >= s + 1 and product_min >= max_margin


def sieve_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            start = p*p
            sieve[start::p] = bytes((limit - start) // p + 1)
    return [p for p in range(3, limit + 1, 2) if sieve[p]]


def tight_triples():
    primes = sieve_primes(isqrt(high + 10))
    # The last five odd positions supply upper neighbors for the final x in a block.
    block_size = 1 << 16
    for first in range(low, high + 1, 2 * block_size):
        count = min(block_size, (high - first) // 2 + 1)
        size = count + 5
        flags = bytearray(b"\x01") * size
        for p in primes:
            multiple = ((first + p - 1) // p) * p
            if multiple % 2 == 0:
                multiple += p
            index = (multiple - first) // 2
            if index < size:
                flags[index::p] = bytes((size - index - 1) // p + 1)
        # Byte i is one exactly when first+2i is prime. A shifted intersection
        # identifies all starting positions for one of the ten gap patterns.
        lanes = int.from_bytes(flags, "little")
        for i in range(1, 5):
            for j in range(i + 1, 6):
                matches = lanes & (lanes >> (8*i)) & (lanes >> (8*j))
                window = matches.to_bytes(size, "little")
                pos = window.find(b"\x01", 0, count)
                while pos >= 0:
                    x = first + 2*pos
                    yield x, x + 2*i, x + 2*j
                    pos = window.find(b"\x01", pos + 1, count)


if __name__ == "__main__":
    check_scalar_bounds()
    triples = 0
    active = 0
    minimum = None
    for x, y, z in tight_triples():
        triples += 1
        assert 6 <= z - x <= 10
        core = m*x*y*z
        sigma = s*(1 + x)*(1 + y)*(1 + z)
        deficit = 2*core - sigma
        assert deficit > 0
        w_max = (sigma - 1) // deficit
        if w_max <= z:
            continue
        active += 1
        excess = sigma - deficit*w_max
        assert excess > 3*m*m
        candidate = (excess, x, y, z, w_max)
        if minimum is None or candidate < minimum:
            minimum = candidate
    assert (triples, active) == (616331, 616331)
    assert minimum[0] == 71601025265638249392
    print("triples, active, smallest positive excess and its integer witness")
    print(triples, active, minimum)

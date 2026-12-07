"""Check the finite examples in the full-core applicability theorem by direct divisors."""
from math import gcd, isqrt


def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return small + [n // d for d in reversed(small) if d * d < n]


def subset_bits(coins):
    bits = 1
    for coin in coins:
        bits |= bits << coin
    return bits


def has(bits, target):
    return (bits >> target) & 1


def main():
    seed = divisors(315)
    assert sum(seed) == 624 and sum(seed[:-1]) == 309
    assert sum(divisors(11025)) == 22971
    for extra in ([317], [317, 631]):
        assert not has(subset_bits(seed + extra), 942)
    for k in range(3, 2000, 2):
        coins = divisors(k)
        total = sum(coins)
        gap = 2 * k - total
        if gap <= 0:
            continue
        bits = subset_bits(coins)
        for step in divisors(gcd(total, k)):
            if step < gap:
                assert not has(bits, k - step)

    n = 20130975
    full = divisors(n)
    excess = sum(full) - 2 * n
    assert excess == 70290
    assert all(sum(divisors(n // p)) < 2 * (n // p) for p in [3, 5, 17, 19, 277])
    assert gcd(225, n // 225) == 1
    core = divisors(225)
    assert 2 * 225 - sum(core) == 47 and 225 % 47 != 0
    assert all(has(subset_bits(core), j) for j in range(68, 111))
    # Rows are formed from literal divisors, including the unit row.
    reserve = [277 * c for c in [3, 5, 9, 225]]
    coins = core + [17 * d for d in core] + [19 * d for d in core]
    assert len(set(coins + reserve)) == len(coins) + len(reserve)
    assert set(coins + reserve) <= set(full[:-1])
    bits = subset_bits(coins)
    assert all(has(bits, j - sum(reserve)) for j in range(69550, 71105))
    witness = reserve + [17*25, 17*45, 19*3, 19*25, 19*75, 9, 25, 75]
    assert len(set(witness)) == len(witness) == 12
    assert set(witness) <= set(full[:-1]) and sum(witness) == excess
    seed2 = 15550425
    m_sigma = sum(divisors(seed2))
    seed_excess = m_sigma - 2 * seed2
    assert (m_sigma, seed_excess, gcd(seed2, seed_excess)) == (31182528, 81678, 3)
    for value in (n, seed2):
        square_unitary = [d for d in divisors(value) if gcd(d, value // d) == 1 and isqrt(d)**2 == d]
        assert square_unitary == [1, 9, 25, 225]
        for m in square_unitary:
            gap = 2*m - sum(divisors(m))
            assert sum(divisors(m)) <= 9 * gap
            assert m == 1 or m % gap != 0
    assert [2*(seed2//p) - sum(divisors(seed2//p)) for p in (3, 5, 11, 61, 103)] == [
        772326, 184842, 228806, 6906, 2118]
    witness2 = [671*c for c in (9,15,75)] + [61*c for c in (3,5,15,45)]
    witness2 += [103*c for c in (3,5,9,15,75)] + [5,75]
    assert len(witness2) == len(set(witness2)) and sum(witness2) == seed_excess
    assert set(witness2) <= set(divisors(seed2)[:-1])
    print("N=15550425, actual E=81678, all five maximal deletions deficient.")
    print("Both primitive controls have exactly four square unitary divisors; only 1 can be complete.")
    print("Core 315 has open gap (309,315); target 942 misses both permitted small-divisor sets.")
    print("Core 225: every integer from 69550 through 71104 is represented with the reserve.")
    print("N=20130975, actual E=70290, 12 distinct proper divisors, every maximal deletion deficient.")


if __name__ == "__main__":
    main()

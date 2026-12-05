"""Exact divisor packets for next prime multiples of primitive abundant integers."""

from itertools import accumulate
from math import isqrt
import sys


def sieve(limit):
    smallest = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if smallest[p] == p:
            for n in range(p * p, limit + 1, p):
                if smallest[n] == n:
                    smallest[n] = p
    sigma = [1] * (limit + 1)
    component = [1] * (limit + 1)
    for n in range(2, limit + 1):
        p = smallest[n]
        m = n // p
        if m % p:
            component[n] = p
            sigma[n] = (1 + p) * sigma[m]
        else:
            component[n] = component[m] * p
            sigma[n] = sigma[m] + component[n] * sigma[n // component[n]]
    return smallest, sigma


def factor(n, smallest):
    items = []
    while n > 1:
        p = smallest[n]
        power = 1
        while n % p == 0:
            n //= p
            power *= p
        items.append((p, power))
    return items


def divisors(factors):
    values = [1]
    for p, power in factors:
        old = values.copy()
        while power > 1:
            values.extend(power * d for d in old)
            power //= p
    return sorted(values)


def subset_mask(coins, top):
    mask = 1
    keep = (1 << (top + 1)) - 1
    for coin in coins:
        if coin > top:
            break
        mask = (mask | (mask << coin)) & keep
    return mask


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def interval_start(target_bits, width, lower, upper):
    if width < 1 or upper < lower:
        return None
    runs = target_bits
    span = 1
    while 2 * span <= width:
        runs &= runs >> span
        span *= 2
    runs &= runs >> (width - span)
    candidates = runs & ((1 << (upper + 1)) - (1 << lower))
    return (candidates & -candidates).bit_length() - 1 if candidates else None


def constructive(divs, q):
    """Each new packet is extracted when a sorted prefix first repeats a residue."""
    packets = []
    pending = []
    seen = {0: 0}
    total = 0
    for d in divs:
        pending.append(d)
        total += d
        residue = total % q
        if residue not in seen:
            seen[residue] = len(pending)
            continue
        begin = seen[residue]
        block = pending[begin:]
        packets.append(sum(block) // q)
        assert sum(block) % q == 0 and max(block) <= d
        pending = pending[:begin]
        seen = {0: 0}
        total = 0
        for i, value in enumerate(pending, 1):
            total += value
            seen[total % q] = i
        yield d, sorted(packets)


def packet_spacing(packets):
    total = 0
    gap = 0
    for h in packets:
        gap = max(gap, h - total)
        total += h
    return gap, total


def repair(n, factors, ds, excess, q):
    cofactor_divs = divisors([(p, power) for p, power in factors if p != q])
    sigma_m = sum(cofactor_divs)
    max_h = sigma_m // q
    # A proper-divisor representation yields an unconditional repair in q*n.
    target_bits = subset_mask(ds[:-1], excess + max_h + max(cofactor_divs)) >> excess
    attainable_m = subset_mask(cofactor_divs, sigma_m)
    baseline = bool((attainable_m >> q) & (target_bits >> 1) & 1)
    size_proof, packet_proof = None, None
    totals = [0, *accumulate(cofactor_divs)]
    for count, y in enumerate(cofactor_divs, 1):
        if count < q:
            continue
        certified_mass = (totals[count - q + 1] + q - 1) // q
        k = interval_start(target_bits, y, 1, certified_mass)
        if k:
            size_proof = (y, certified_mass, k)
            break

    for y, packets in constructive(cofactor_divs, q):
        width, total = packet_spacing(packets)
        packet_sums = subset_mask(packets, total)
        assert width == max(b - a for a, b in zip(bits(packet_sums), list(bits(packet_sums))[1:]))
        assert all((attainable_m >> (q * h)) & 1 for h in bits(packet_sums))
        k = interval_start(target_bits, width, 1, total)
        if k:
            witness = next(h for h in bits(packet_sums) if k <= h < k + width)
            packet_proof = (y, packets, width, total, k, witness)
            break
    exact = next((h for h in range(1, max_h + 1)
                  if (target_bits >> h) & (attainable_m >> (q * h)) & 1), None)
    if size_proof or packet_proof or baseline:
        assert exact
    return baseline, size_proof, packet_proof, exact


def deletion(n, factors, excess):
    proofs = []
    for q, _ in factors:
        cofactor_divs = divisors([(p, power) for p, power in factors if p != q])
        preceding = [(p, power // q if p == q else power) for p, power in factors]
        scaled_divs = divisors(preceding)[:-1]
        scaled_mask = subset_mask(scaled_divs, excess // q)
        unscaled_mask = subset_mask(cofactor_divs, excess)
        pure = bool(unscaled_mask >> excess & 1 or
                    (excess % q == 0 and scaled_mask >> (excess // q) & 1))
        available = 0
        for m, y in enumerate(cofactor_divs, 1):
            if (q - 1) * y > excess:
                break
            available += y
            if m < q - 1:
                continue
            low = (q - 1) * y
            high = available - 2 * low
            if high < low:
                continue
            first = max(0, (excess - high + q - 1) // q - y + 1)
            last = (excess - low) // q - y + 1
            start = interval_start(scaled_mask, y, first, last)
            if start is None:
                continue
            x = excess - q * (start + y - 1)
            assert low <= x <= high
            assert any(unscaled_mask >> (x + q * j) & 1 for j in range(y))
            proofs.append((q, y, start, pure))
            break
    return proofs


def carry_controls():
    for q, factors in [(31, [(2, 8), (29, 29)]), (127, [(2, 16), (41, 41)])]:
        ds = divisors(factors)
        m, total = ds[-1], sum(ds)
        digits = list(bits(subset_mask(ds, total)))
        proper = set(bits(subset_mask(ds[:-1], total - m)))
        gap, check_total = packet_spacing(ds)
        assert check_total == total and gap == 2 * m - total
        cap = (total - 1) // (q - 1)
        reachable = {0}
        maxima = []
        for depth in range(1, cap + 1):
            reachable = {(c + x) // q for c in reachable for x in digits if (c + x) % q == 0}
            assert reachable == set(range(max(reachable) + 1))
            maxima.append(max(reachable))
            if any(m - c in proper for c in reachable):
                break
        assert maxima[-2:] == [gap - 1, gap]
        print("all-height control", (m, q), "S", total, "gap=deficiency", gap,
              "contiguous carry maxima", maxima, "first semiperfect exponent", depth)

    # The general all-residue criterion can directly certify an odd primitive input.
    support = [3, 5, 7, 29, 31, 37]
    n, total = 1, 1
    for p in support:
        n *= p
        total *= p + 1
    excess = total - 2 * n
    assert all(total // (p + 1) < 2 * (n // p) for p in support)
    print("direct odd control", n, "excess", excess,
          "q,Y,L,single-row", deletion(n, [(p, p) for p in support], excess))


def run(limit):
    smallest, sigma = sieve(limit)
    primitive = [0, 0]
    weird = []
    odd_direct = {}
    for n in range(2, limit + 1):
        if sigma[n] <= 2 * n:
            continue
        factors = factor(n, smallest)
        if any(sigma[n // p] >= 2 * (n // p) for p, _ in factors):
            continue
        primitive[n % 2] += 1
        ds = divisors(factors)
        excess = sigma[n] - 2 * n
        if subset_mask(ds[:-1], excess) >> excess & 1:
            if n % 2:
                direct_proofs = deletion(n, factors, excess)
                if direct_proofs:
                    odd_direct[n] = direct_proofs
            continue
        weird.append((n, factors, ds, excess))
    print("inclusive primitive scan", limit, "even", primitive[0], "odd", primitive[1],
          "primitive weird", len(weird), "odd weird", sum(n % 2 for n, *_ in weird))
    print("direct odd truncated-residue certificates",
          len(odd_direct), sum(map(len, odd_direct.values())))
    print("direct odd rows", odd_direct)
    groups = {name: [] for name in ("singleton", "size", "packets", "exact positive",
                                     "size beyond singleton", "packets beyond singleton",
                                     "exact beyond packets and size and singleton",
                                     "next multiple weird")}
    for n, factors, ds, excess in weird:
        for q, _ in factors:
            pair = (n, q)
            baseline, coarse, actual, exact = repair(n, factors, ds, excess, q)
            for name, outcome in (("singleton", baseline), ("size", coarse),
                                  ("packets", actual), ("exact positive", exact),
                                  ("size beyond singleton", coarse and not baseline),
                                  ("packets beyond singleton", actual and not baseline),
                                  ("exact beyond packets and size and singleton",
                                   exact and not any((actual, coarse, baseline)))):
                if outcome:
                    groups[name].append(pair)
            # Independent brute-force proper-divisor check in q*n.
            next_factors = [(p, power * q if p == q else power) for p, power in factors]
            next_divs = divisors(next_factors)
            next_excess = sum(next_divs) - 2 * n * q
            direct = bool(subset_mask(next_divs[:-1], next_excess) >> next_excess & 1)
            if not direct:
                groups["next multiple weird"].append(pair)
            assert direct == bool(exact)
            if n in (70, 836):
                print("endpoint", pair, "unit", baseline, "size", coarse,
                      "packets", actual, "exact least positive", exact)
    print("all prime-coordinate tests", sum(len(factors) for _, factors, _, _ in weird))
    for name, pairs in groups.items():
        print(name, len(pairs), "odd q", sum(q % 2 for _, q in pairs))
        if name.endswith("singleton") and name != "singleton" or name == "next multiple weird":
            print("pairs", ";".join(f"{n},{q}" for n, q in pairs))


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 100_000)
    carry_controls()

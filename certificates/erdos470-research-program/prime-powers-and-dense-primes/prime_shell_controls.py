"""Exact finite tests of the Goldbach–Lev shell construction."""
from math import gcd

import numpy as np
from sympy import primerange


def certify(y, modulus, expected_slots):
    primes = [p for p in primerange(y, 2 * y) if p % modulus == 1 % modulus]
    seed = primes[:len(primes) // 2]
    assert sum(seed) <= sum(primes[len(seed):])
    # Keep the same pool while testing the slot counts 2 through 65.
    # Unused reserved primes can remain in the seed as ordinary coins.
    reserved, pool = seed[:130], np.array(seed[130:], dtype=np.int64)
    counts = np.zeros(4 * y + 1, dtype=np.int32)
    for j, p in enumerate(pool):
        # Distinct later primes give distinct indices in this vectorized update.
        counts[p + pool[j+1:]] += 1
    assert counts.sum() == len(pool) * (len(pool) - 1) // 2
    for slots in range(2, min(65, len(reserved)//2) + 1):
        popular = np.flatnonzero(counts > 2 * slots)
        n = len(popular) + 3
        ceiling = (4*y - 1 + n - 3) // (n - 2)
        if slots <= 2 * ceiling or slots * (n - 1) < 2 * y:
            continue
        assert slots == expected_slots
        # Exercise greedy lifting on a worst-multiplicity surviving target,
        # deliberately asking for exactly the same pair sum at every slot.
        target = int(min(popular, key=lambda t: counts[t]))
        coins = set(map(int, pool))
        used = set()
        for p in sorted(coins):
            q = target - p
            if p < q and q in coins and p not in used and q not in used:
                used.update((p, q))
                if len(used) == 2 * slots:
                    break
        assert len(used) == 2 * slots and sum(used) == slots * target
        assert all(gcd(u, v) == 1 for u, v in
                   zip(reserved[:2*slots:2], reserved[1:2*slots:2]))
        print(f"Y={y} mod={modulus} support={len(primes)} seed={len(seed)} "
              f"pool={len(pool)} K={slots} popular={len(popular)} "
              f"Lev_width>={slots*(n-1)} edge<={4*slots*y} "
              f"greedy_target={target} distinct_coins={len(used)}")
        r, edge, total = 127, 4*slots*y, sum(primes)
        width = total - 2*edge
        pair_mass = (total*total - sum(p*p for p in primes)) // 2
        after_scaled_primes = width + r*total
        after_pairs = after_scaled_primes + pair_mass
        assert width >= 2*r*y
        assert after_scaled_primes >= 4*y*y
        assert after_pairs >= max(4*r*y*y, 2*edge)
        # At these finite inputs the predecessor ratio exceeds 2, which
        # suffices once D is greater than the current width and 2*edge.
        assert len(primes)**2 >= 2*128*y
        print(f"  two-row input r={r} initial_width={width} "
              f"after_rq={after_scaled_primes} after_qq={after_pairs} "
              f"predecessor_ratio={len(primes)**2}/{128*y}")
        return
    assert expected_slots is None
    print(f"Y={y} mod={modulus} support={len(primes)} seed={len(seed)} "
          f"pool={len(pool)} no certificate for K=2..{min(65, len(reserved)//2)}")


if __name__ == "__main__":
    certify(100000, 1, 21)
    certify(400000, 3, 59)
    certify(4000, 1, None)

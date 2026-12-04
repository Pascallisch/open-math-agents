"""Replay the 819-gap, the singleton terminal arithmetic and the three controls."""
import json
from math import gcd, lcm, prod
from cofactor_normalized_divisors import divisors, subsets


V = 3003**2
GAMMA = 819
S0 = V - GAMMA
W0 = V // GAMMA
K0 = 2 * W0 - 1
ANCHORS = [9028609, 9513071, 9557113, 9953491, 10217743, 10746247,
           10834331, 10966457, 11010499, 11494961, 12067507, 12596011]


def control(bases):
    reduced_core = prod(base**2 for base in bases)
    sigma_reduced = prod(base**2 + base + 1 for base in bases)
    w = W0 * reduced_core
    p = 2 * w + 15
    q, remainder = divmod(p * (2 * w - W0), 16)
    assert remainder == 15
    normalized_target = p * W0 - 1
    stationary_error = reduced_core - K0 * (sigma_reduced - reduced_core) - 1
    sigma = (V + S0) * sigma_reduced
    physical_core = V * reduced_core
    assert 2 * physical_core - sigma == GAMMA * (1 + stationary_error)
    true_excess = sigma * (p + 1) * (q + 1) - 2 * physical_core * p * q
    assert true_excess == GAMMA * (normalized_target - stationary_error * (p + 1) * (q + 1))
    return dict(bases=bases, p=p, q=q, digits=[len(str(p)), len(str(q))],
                actual_stationarity_error=stationary_error, actual_excess=true_excess,
                stationary_excess=GAMMA * normalized_target)


def reduced_row_test():
    repairs = 0
    small_target = 0
    for w in range(3, 100, 2):
        k = 2 * w - 1
        for d in range(2, 2 * w, 2):
            p = k + d
            if d * d >= p:
                break
            for q in range(p + 2, k + k * (k + 1) // d + 1, 2):
                h = k * (k + 1) - d * (q - k)
                if h <= 0 or h % p <= k:
                    continue
                n = (h + p - 1) // p
                r = p * n - h
                assert 0 < r < d and d * (q + 1) == p * (2 * w - n) + r
                if h < q:
                    assert (d + 1) * n <= 2 * w
                    small_target += 1
                else:
                    assert d <= q % p < p - d
                    a, b = divmod(h - q, p)
                    assert 0 <= a <= k and 0 <= b <= k
                    repairs += 1
    return dict(third_row_repairs=repairs, small_targets=small_target)


def main():
    ranges = subsets(divisors(V))
    gaps = [(end, start) for (_, end), (start, _) in zip(ranges, ranges[1:])]
    assert [(a, b) for a, b in gaps if b - a > 3] == [(S0, V)]
    allowed_r = {}
    for d in range(2, 18, 2):
        modulus = 2 * d
        residues = set()
        # Every class coprime to gcd(modulus,V) has a lift coprime to V.
        for z in range(1, modulus, 2):
            if gcd(z, gcd(modulus, V)) != 1:
                continue
            w = W0 * z**2
            residues.add(-(2 * w + d - 1) * (2 * w - W0) % modulus)
        allowed_r[d] = sorted(residues)
    assert allowed_r == {2:[3], 4:[5], 6:[11], 8:[9], 10:[11,19],
                         12:[5], 14:[7], 16:[1]}
    actual = control([])
    assert actual['p'] == 22037 and actual['q'] == 15165587
    assert actual['actual_excess'] == GAMMA * (17905 + 10322 * actual['p'] + actual['q'])
    modulus = lcm(22021, *range(1, 44))
    z = 1579 * modulus - 1
    one = control([z])
    assert one['actual_stationarity_error'] == (z + 1) * (z - 22022)
    assert one['actual_stationarity_error'] % modulus == 0
    assert one['q'] > one['stationary_excess'] > 0 > one['actual_excess']
    b = 3957834329
    cluster = control(ANCHORS + [b])
    assert all(V < t <= 2 * (S0 - 13) for t in ANCHORS)
    assert ANCHORS[-1] - ANCHORS[0] >= 832
    assert all((t + 1) % 44042 == 0 for t in cluster['bases'])
    u = V * prod(t**2 for t in ANCHORS)
    s = (V + S0) * prod(t**2 + t + 1 for t in ANCHORS) - u
    lower = V + 7
    assert b * GAMMA <= s - 2 * lower + 1
    assert u <= (1 + b) * s - 2 * lower + 1
    assert cluster['actual_stationarity_error'] % 44042 == 0
    assert cluster['q'] > cluster['stationary_excess'] > 0 > cluster['actual_excess']
    print(json.dumps(dict(gap=[S0, V], residue_table=allowed_r,
                          small_replay=reduced_row_test(), old_control=actual,
                          one_prime_modulus=modulus, one_prime_control=one,
                          cluster_modulus=44042, cluster_control=cluster),
                     separators=(',', ':')))


if __name__ == '__main__':
    main()

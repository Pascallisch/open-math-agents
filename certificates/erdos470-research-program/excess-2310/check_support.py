"""All-exponent checks and the exact excess-2310 support condition."""
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path


def main():
    root = Path(__file__).resolve().parent
    arithmetic = run_path(str(root / "duet_intervals.py"))
    bottom_up = run_path(str(root / "carries.py"))["audit"]
    top_down = run_path(str(root / "audit_top_down.py"))["top_down"]
    primes = arithmetic["primes"]
    runs = arithmetic["proper_ranges"]([3, 5, 7, 11])
    digits = {x + offset for low, high in runs for x in range(low, high + 1)
              for offset in (0, 1155)}
    holes = sorted(set(range(2305)) - digits)
    assert holes == [2, 1147, 1150, 1151, 1152, 1153, 1154, 1157, 2302]
    forbidden = [p for p in primes(13, 2310) if 2310 - p not in digits]
    assert forbidden == [1153, 1163]
    print("full core holes", holes, "exceptional bases", forbidden, flush=True)
    certs = {3: [1155, 693, 385, 77], 5: [1925, 385], 7: [1617, 539, 147, 7],
             11: [1815, 385, 105, 5]}
    for prime, pieces in certs.items():
        assert len(pieces) == len(set(pieces)) and sum(pieces) == 2310
        assert all(1155 * prime % d == 0 and d < 1155 * prime for d in pieces)
    p_list = list(primes(13, 1151))
    count_low = count_high = 0
    for p in p_list:
        result = bottom_up(1155, p)
        passed, count = top_down(1155, p)
        assert result.get("all_exponents_covered") and passed
        count_low += result["states_seen"]
        count_high += count
    print("all powers", len(p_list), "primes", count_low, count_high, "states", flush=True)
    offsets = {1: 1157, 5: 1153, 7: 1151, 11: 1147}
    for r, y in offsets.items():
        assert y not in digits and (r + y) % 12 == 6
    for p in primes(1153, 2310):
        e = p + offsets[p % 12]
        assert 2304 < e < 3 * p and e < p * p
        assert e - p not in digits
    for prefix, expected in [((), 7), ((1153,), 5), ((1163,), 5), ((1153, 1163), 3)]:
        core = 1155 * prod(prefix)
        sigma = 2304 * prod(p + 1 for p in prefix)
        ix = Fraction(sigma, core)
        for k, p in enumerate(primes(2311, 2500), 1):
            ix *= Fraction(p, p - 1)
            if ix > 2:
                break
        assert k == expected
        common = gcd(sigma, 2 * core)
        assert 2310 % common == 0
        print("prefix", prefix, "min rank", k, "equation", sigma // common,
              2 * core // common, 2310 // common)


if __name__ == "__main__":
    main()

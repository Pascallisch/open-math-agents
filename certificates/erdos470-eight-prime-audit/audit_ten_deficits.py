"""Replay every signed two-prime deficit equation in check_ten_repeated.py.

Run with python3 -I audit_ten_deficits.py. For each window, compare the
production sum/product method with a direct scan using the factor identity.
"""

from collections import Counter
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ten_repeated as proof


EXPECTED_HITS = {
    # (sigma, deficit, target excess, first integer, second integer)
    (916992, 78, -6, 11767, 12939043),
    (1262592, 978, -6, 1291, 271878145),
}


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    original = proof.integer_pairs
    windows = set()
    coordinates = 0
    pair_count = 0
    hits = set()

    def checked(sigma, deficit, low, high, excess):
        nonlocal coordinates, pair_count
        assert low <= high and deficit * low > sigma and excess < 0
        window = (sigma, deficit, low, high, excess)
        assert window not in windows
        windows.add(window)
        coordinates += high - low + 1

        common = gcd(sigma, deficit)
        assert excess % common == 0
        s, d, e = sigma // common, deficit // common, excess // common
        # (dp-s)(dq-s) = s(s+d)-de. For each p, a positive divisor h=dp-s
        # determines the sole possible q. The smaller factor must belong to p.
        numerator = s * (s + d) - d * e
        pairs = []
        for h in range(d * low - s, d * high - s + 1, d):
            k, remainder = divmod(numerator, h)
            if remainder or h >= k:
                continue
            q, remainder = divmod(k + s, d)
            if not remainder:
                p = (h + s) // d
                pairs.append((p, q))
                pair_count += 1
                hits.add((sigma, deficit, excess, p, q))
        assert sorted(original(sigma, deficit, low, high, excess)) == pairs
        return pairs

    proof.integer_pairs = checked
    counts = Counter()
    try:
        proof.search(((3, 1), (5, 1), (7, 1), (11, 1)), 1155, 2304, 6, counts)
    finally:
        proof.integer_pairs = original
    assert len(windows) == counts["two-prime deficit equations"] == 90603
    assert coordinates == 77914384
    assert pair_count == len(hits) == 2 and hits == EXPECTED_HITS
    assert 11767 == 7 * 41**2 and 271878145 % 5 == 0
    print(f"{len(windows):,} distinct windows, {coordinates:,} integer first coordinates")
    for sigma, deficit, excess, p, q in sorted(hits):
        m = (sigma + deficit) // 2
        print(f"m={m}, target deficit={-excess}, (p,q)=({p},{q})")


if __name__ == "__main__":
    verify()

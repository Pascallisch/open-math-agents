"""Check all proper divisors in each close-triple prefix at the deficit-six core."""
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nine_blocks import divisors
from check_ten_outer_close import tight_triples


CORE = 815634435
SIGMA = 2 * CORE - 6
FACTORS = (3, 5, 7, 11, 547, 1291)


def append(intervals, d):
    """Union of the old subset sums and their translate by the new entry."""
    merged = []
    for lo, hi in sorted(intervals + [(a + d, b + d) for a, b in intervals]):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
        else:
            merged.append((lo, hi))
    return merged


def core_profile(ds):
    intervals = [(0, 0)]
    total = gap = 0
    for d in ds:
        gap = max(gap, d - total)
        total += d
        intervals = append(intervals, d)
    assert total == SIGMA and gap == 6
    return intervals, gap


def verify_triple(x, y, z, ds, initial, gap):
    u = CORE * x * y * z
    sigma = SIGMA * (x + 1) * (y + 1) * (z + 1)
    deficit = 2*u - sigma
    assert deficit > 0

    # All 64 divisors of CORE are proper in u. Append the other 447 in
    # increasing order, omitting u itself from the final scaled copy.
    scales = (x, y, z, x*y, x*z, y*z, x*y*z)
    rest = sorted(d * scale for scale in scales for d in ds)
    assert len(rest) == 448 and rest[-1] == u
    intervals = initial
    total = SIGMA
    i = 0
    while rest[i] <= 5*x:
        d = rest[i]
        gap = max(gap, d - total)
        total += d
        intervals = append(intervals, d)
        i += 1

    # Complement symmetry gives a unique interval containing the midpoint.
    margin = next(lo for lo, hi in intervals if lo <= total // 2 and hi >= total - lo)
    assert gap == 6 and margin >= 1
    for d in rest[i:-1]:
        assert d <= total - 2*margin + 1
        total += d
    assert total == sigma - u

    # E = sigma - deficit*w. Every positive such E is at least its least
    # positive residue. For every admissible w, appending the w-scaled
    # copy of the entire proper-divisor list preserves the central interval.
    least = sigma % deficit or deficit
    last_max = (sigma - 1) // deficit
    assert least >= margin
    assert gap * last_max <= total - 2*margin + 1
    assert sigma <= (z + 2) * total - margin
    return deficit, least, margin


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ds = divisors(tuple((p, 1) for p in FACTORS))
    assert prod(FACTORS) == CORE and len(ds) == 64 and sum(ds) == SIGMA
    initial, gap = core_profile(ds)
    count = max_margin = 0
    min_deficit = min_excess = None
    for x, y, z in tight_triples():
        deficit, least, margin = verify_triple(x, y, z, ds, initial, gap)
        min_deficit = deficit if min_deficit is None else min(deficit, min_deficit)
        min_excess = least if min_excess is None else min(least, min_excess)
        max_margin = max(max_margin, margin)
        count += 1
    assert count == 616331
    print("Triples", count)
    print("Minimum deficit", min_deficit)
    print("Minimum possible positive excess", min_excess)
    print("Maximum margin", max_margin)


if __name__ == "__main__":
    verify()

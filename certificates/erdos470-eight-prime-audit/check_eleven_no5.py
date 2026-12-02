"""Reduce eleven-factor odd weird numbers omitting 5 to one prescribed-excess equation."""

from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

certificate_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(certificate_dir))
sys.path.insert(0, str(certificate_dir.parent / "erdos470-coprime-to-six"))
from check_nine_blocks import fang, nextprime, profile
from check_factor_bound import integer_pairs

RETAINED = tuple((p, 1) for p in (3, 7, 11, 17, 19, 23, 29))


def possible_excess(e, common, sigma, last):
    h = gcd(e // common, sigma // common)
    # Every prime of h must occur in the fresh cofactor.
    return h == 1 or (h > last and h % 5 != 0)


def size_below_fang(blocks, m, sigma, remaining):
    p = nextprime(blocks[-1][0])
    if p == 5:
        p = 7
    k = p**(remaining - 1)
    j = (p + 1)**(remaining - 1)
    denominator = 2*m*k - sigma*j
    return denominator > 0 and m*sigma*k*j < 10**28 * denominator


def profile_bounds(blocks, m, sigma, remaining):
    """Return inclusive first-prime cutoff and an optional final exceptional endpoint."""
    if not blocks:
        return 0, None
    common = gcd(2*m, sigma)
    if common * (sigma - m) < 2*(remaining - 2)*m:
        return 0, None
    result = profile(blocks)
    if result is None:
        return 0, None
    margin, gap, hits = result
    last = blocks[-1][0]
    if any(possible_excess(e, common, sigma, last) and not (hits >> e) & 1
           for e in range(common, margin, common)):
        if margin > 10**14 or not size_below_fang(blocks, m, sigma, remaining):
            return 0, None
    a = sigma - m - 2*margin + 1
    deficit = 2*m - sigma
    if 2*remaining*m*gap <= common*a and (sigma - m - margin)*(last + 1) >= sigma:
        return (2*remaining*m - 1) // deficit, None
    cap = min(a, (m + a) // gap)
    if cap <= 0 or (gap + 1)*a < gap*m:
        return 0, None
    if cap*common >= 2*(remaining - 1)*m:
        return cap, None
    if remaining >= 3 and cap*deficit >= 2*remaining*m and cap*common >= 2*(remaining - 2)*m:
        required = (2*(remaining - 1)*m + cap - 1) // cap
        return 0, (sigma + required - 1) // deficit
    return 0, None


def terminal(blocks, m, sigma, low, high, q_max, n_max, e_max, stats):
    if fang(n_max, e_max):
        return
    margin, gap, hits = profile(blocks)
    total = sigma - m
    q_min = blocks[-1][0] + 1
    if low is not None:
        assert gap*high <= total - 2*margin + 1
        total *= low + 1
        q_min = low + 1
    assert gap*q_max <= total - 2*margin + 1
    assert e_max <= (q_min + 1)*total - margin
    stats["terminal intervals"] += 1
    assert margin <= 10**14
    if n_max < 10**28:
        return
    deficit = 2*m - sigma
    common = gcd(sigma, deficit)
    pair_high = high
    if low is not None:
        # The convex size bound decreases throughout the sorted p<q interval.
        lo, hi = low, high
        while lo <= hi:
            p = (lo + hi) // 2
            if m*sigma*p*(p + 1) >= 10**28*(deficit*p - sigma):
                lo = p + 1
            else:
                hi = p - 1
        pair_high = hi
    for e in range(common, margin, common):
        if hits >> e & 1 or not possible_excess(e, common, sigma, blocks[-1][0]):
            continue
        stats["terminal excess tests"] += 1
        if low is None:
            q, rem = divmod(sigma - e, deficit)
            assert rem or q < q_min or q > q_max or fang(m*q, e)
        elif pair_high >= low:
            for p, q in integer_pairs(sigma, deficit, low, pair_high, e):
                assert q > q_max or fang(m*p*q, e)


def visit(blocks, m, sigma, remaining, stats):
    assert sigma < 2*m
    if blocks == RETAINED:
        stats["retained"] += 1
        return
    last = blocks[-1][0] if blocks else 1
    deficit = 2*m - sigma
    cutoff, upper = profile_bounds(blocks, m, sigma, remaining)
    lower = max(last, cutoff)
    if cutoff:
        stats["prefix certificates"] += 1
    if upper is not None:
        stats["two-block certificates"] += 1
    if sigma*(lower + 2)**remaining <= 2*m*(lower + 1)**remaining:
        return
    if remaining == 1:
        q_max = (sigma - 1) // deficit
        if q_max > lower:
            terminal(blocks, m, sigma, None, None, q_max, m*q_max, sigma - deficit*(lower + 1), stats)
        return

    excluded = max(lower, sigma // deficit)
    if remaining == 2:
        p = sigma // deficit + 1
        e = sigma*(p + 1) - deficit*p*p
        if p > lower and e > 0 and not fang(m*p*p, e):
            margin, gap, hits = profile(blocks)
            assert gap*p <= sigma-m-2*margin+1 and e <= (p+1)*(sigma-m)-margin
            assert e >= margin or hits >> e & 1
            stats["terminal squares"] += 1
        high = (sigma + isqrt(sigma*(sigma+deficit)-1)) // deficit
        low = excluded + 1
        if high - excluded <= 3000:
            if high <= excluded:
                return
            low = nextprime(excluded)
        if low > high:
            return
        q_max = (sigma*(low+1)-1)//(deficit*low-sigma)
        n_max = max(m*sigma*p*(p+1)//(deficit*p-sigma) for p in (low, high))
        terminal(blocks,m,sigma,low,high,q_max,n_max,sigma*(high+1),stats)
        return

    if upper is not None and upper <= excluded:
        return
    if sigma*(excluded+2)**remaining <= 2*m*(excluded+1)**remaining:
        return
    p = nextprime(excluded)
    while (upper is None or p <= upper) and sigma*(p+1)**remaining > 2*m*p**remaining:
        if p != 5:
            power = geometric = 1
            for a in range(1, remaining+1):
                power *= p
                geometric += power
                v, t = m*power, sigma*geometric
                if t >= 2*v:
                    if a == remaining and t > 2*v and not fang(v, t-2*v):
                        margin, _, hits = profile(blocks+((p,a),))
                        assert t-2*v <= t-v-margin and (t-2*v >= margin or hits >> (t-2*v) & 1)
                    break
                if a < remaining:
                    visit(blocks+((p,a),), v, t, remaining-a, stats)
        p = nextprime(p)


def verify_retained():
    m = prod(p for p, _ in RETAINED)
    sigma = prod(p+1 for p, _ in RETAINED)
    deficit = 2*m - sigma
    common = gcd(sigma, 2*m)
    margin, gap, hits = profile(RETAINED)
    assert (m, sigma, deficit, common, margin, gap) == (49766871, 99532800, 942, 6, 17, 3)
    assert [e for e in range(common, margin, common) if not hits >> e & 1] == [6]
    a = sigma-m-2*margin+1
    cap = min(a, (m+a)//gap)
    assert (gap+1)*a >= gap*m and cap*deficit >= 8*m and cap*common >= 2*m
    k1, k2 = ((2*i*m+cap-1)//cap for i in (3,2))
    assert (k1,k2) == (10,7)
    delta = 6
    assert (sigma+delta) % deficit
    disc = sigma*sigma + 4*deficit*(sigma+delta)
    assert isqrt(disc)**2 != disc
    lo = sigma//deficit+1
    hi = (sigma+isqrt(sigma*(sigma+deficit)+delta*deficit))//deficit
    for p in range(lo, hi+1):
        q, rem = divmod(sigma*(p+1)+delta, deficit*p-sigma)
        assert rem or q <= p
    assert nextprime(lo-1) == 105667
    assert sigma*(422646+1)**4 > 2*m*422646**4
    assert sigma*(422647+1)**4 <= 2*m*422647**4
    assert nextprime(422626) == 422627 and nextprime(422627) > 422646
    assert -pow(157, -1, sigma//6) % (sigma//6) == 4332107


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify_retained()
    counts = Counter()
    visit((), 1, 1, 11, counts)
    assert counts["retained"] == 1
    print(dict(sorted(counts.items())))

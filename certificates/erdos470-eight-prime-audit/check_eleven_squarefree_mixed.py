"""Alternative final two-block interval for the fifth and sixth square positions."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_squarefree import eligible, terminal_for, verify_position
from check_eleven_nine_distinct import has_small_prime, inherited_profile
from check_ten_compositions import final_power
from check_ten_repeated import fang, nextprime, primes_between


def mixed_terminal(blocks, m, sigma, exponents, stats):
    """Return True if the whole p^a q^b interval has been certified."""
    a, b = exponents
    assert exponents in ((1, 2), (2, 1))
    deficit = 2*m - sigma
    assert deficit > 0
    last = blocks[-1][0]
    low = max(last+1, sigma//deficit+1)
    if a == 2:
        root = isqrt(sigma**2 + 4*sigma*deficit)
        low = max(low, (sigma+root)//(2*deficit)+1)
    high = (4*m-1)//deficit
    if low > high:
        return True
    result = inherited_profile(blocks)
    if result is None:
        return False
    margin, gap, hits = result
    total = sigma-m
    if gap*high > total-2*margin+1 or ((low+1)*total-sigma)*(low+1) < margin:
        return False

    first_sigma = sigma*(low+1 if a == 1 else low*low+low+1)
    first_deficit = 2*m*low**a-first_sigma
    assert first_deficit > 0
    q_max = first_sigma//first_deficit+1
    if q_max*gap > total*(1+low)-2*margin+1:
        return False
    stats['alternative mixed windows'] += 1
    if fang(m*high**a*q_max**b, margin-1):
        return True
    common = gcd(sigma, 2*m)
    holes = [e for e in range(common, margin, common) if eligible(e)
             and not ((hits >> e) & 1) and not has_small_prime(gcd(e//common, sigma//common), last)]
    if not holes:
        return True

    for p in primes_between(low-1, high):
        power = p**a
        first_sigma = sigma*(p+1 if a == 1 else p*p+p+1)
        first_deficit = 2*m*power-first_sigma
        assert first_deficit > 0
        for e in holes:
            if b == 1:
                q, remainder = divmod(first_sigma-e, first_deficit)
                if remainder:
                    continue
            else:
                q = first_sigma//first_deficit+1
                if first_sigma*(q+1)-first_deficit*q*q != e:
                    continue
            if q <= p or fang(m*power*q**b, e) or nextprime(q-1) != q:
                continue
            final_power(blocks+((p, a),), m*power, first_sigma, b, Counter(),
                        eligible, terminal_for, inherited_profile)
            stats['alternative full replay'] += 1
            break
    return True


if __name__ == '__main__':
    positions = (5, 6) if len(sys.argv) == 1 else (int(sys.argv[1]),)
    assert len(sys.argv) <= 2 and all(i in (5, 6) for i in positions)
    for position in positions:
        counts = verify_position(position, mixed_terminal)
        assert counts['alternative mixed windows'] == 625928 and counts['nodes'] == 515328

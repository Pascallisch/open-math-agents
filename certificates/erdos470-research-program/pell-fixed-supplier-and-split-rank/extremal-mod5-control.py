"""Independent retained-support rank and size bounds using published mod-5 constants."""

import json
from decimal import Decimal as D, ROUND_FLOOR, getcontext
from fractions import Fraction
from math import factorial, isqrt, prod
from pathlib import Path


getcontext().prec = 75
HERE = Path(__file__).resolve().parent
LOW_LIMIT = 100_000
UPPER_ERROR = D("1e-45")


def split_prefix():
    flags = bytearray(b"\x01") * (LOW_LIMIT + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(LOW_LIMIT) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((LOW_LIMIT - p*p) // p + 1)
    primes = [p for p in range(2, LOW_LIMIT + 1) if flags[p] and p % 5 in (1, 4)]
    primorial = prod(primes)
    totient = prod(p - 1 for p in primes)
    theta = D(primorial).ln()
    log_index = theta - D(totient).ln()
    assert len(primes) == 4777 and theta < D("49680.064")
    assert log_index > D("0.7569940572915366072")
    print("prefix count, theta, saturated log index =", len(primes), theta, log_index)
    return len(primes)


def retained_ratios():
    archive = HERE / "quartic48-seed-largest-sets.json"
    sets = json.loads(archive.read_text())["largest_controls"]
    out = []
    for row in sets:
        companions = row["chosen"]
        low = prod(Fraction(p*p + p + 1, p*p) for p in [19, *companions])
        if 26171 in companions:
            low *= Fraction(1709**19 - 1, (1709 - 1)*1709**18)
        assert low < Fraction(105622, 100000)
        out.append(low)
    print("exact low-body ratios (decimal display) =", [str(D(v.numerator)/v.denominator) for v in out])
    return out


def li_truncation(x):
    u = x.ln()
    return sum(x * factorial(j) / u**(j + 1) for j in range(19))


def integer_floor(value):
    return int(value.to_integral_value(rounding=ROUND_FLOOR))


def certify(label, x, body_cap, target, prefix_count):
    x = D(x)
    t = x.ln()
    delta = (D(target) / body_cap).ln() - UPPER_ERROR
    # Table 1 of Languasco-Zaccagnini prints these constants to 40 decimals.
    constant_upper = -(D("1.22523843853908458005") * D("1.29936454791497798816")).ln()
    log_product = (t.ln()/2 + constant_upper - D("0.7569940572915366072")
                   + D("0.0007432") * (1/t + D("1.5")/t**2) + UPPER_ERROR)
    margin = delta - log_product - UPPER_ERROR
    assert margin > 0

    assert li_truncation(D(10).exp()) < 2528
    pi_lower = (li_truncation(x) - 2528)/2 - D("0.0007752")*x/t**2 - prefix_count - UPPER_ERROR
    theta_lower = x/2 - D("0.0007432")*x/t - D("49680.064") - UPPER_ERROR
    extra_beyond_x = margin * (x-1) - UPPER_ERROR
    rank = integer_floor(pi_lower + extra_beyond_x - UPPER_ERROR) + 1
    size = 4*(theta_lower + max(D(0), extra_beyond_x-1)*t) + D(3).ln()
    log_n = size / D(10).ln() - UPPER_ERROR
    bare_log_n = (4*theta_lower + D(3).ln())/D(10).ln() - UPPER_ERROR
    print(label, "X =", x)
    print("required log mass >", delta, "prefix upper <", log_product)
    print("split prime count >", pi_lower, "extra required above X >", extra_beyond_x)
    print("distinct high bases at least", rank)
    print("log10 N >", log_n, "without slack correction >", bare_log_n)
    return rank, integer_floor(log_n)


def main():
    count = split_prefix()
    caps = retained_ratios()
    assert D("1.05622") * (D(100001)/100000)**2 < D("1.06")
    # For U > 10^7, (8U-18)/(3(U^2-5)) < 8/(3U) < 10^-6.
    assert D(8)/(3*10_000_000) < D("1e-6")
    certify("uniform baseline", "618098650000000000", D("1.06"), "1.999", count)
    rank, size = certify("sharper uniform cap", "864000000000000000", D("1.05622"), "1.999999", count)
    assert rank > 10_726_000_000_000_000 and size > 750_000_000_000_000_000
    for label, x, cap in zip("ABC", ("864620000000000000", "907420000000000000", "907620000000000000"), caps):
        certify("exact low support " + label, x, D(cap.numerator)/cap.denominator + UPPER_ERROR, "1.999999", count)


if __name__ == "__main__":
    main()

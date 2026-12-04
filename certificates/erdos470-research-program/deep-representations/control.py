"""Build a compact semiperfectness certificate and a lower bound on every direct representation."""

from bisect import bisect_right
import json
from math import isqrt, prod
from pathlib import Path


START, END = 101, 11411
CORE_SIZE = 16
RESOLUTION = 64
BIN = 3730
UNIT = 10**25


def primes():
    sieve = bytearray([1]) * (END+1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(END)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes(1+(END-p*p)//p)
    return [p for p in range(START, END+1) if sieve[p]]


def omission_certificate(ps, excess):
    core = ps[:CORE_SIZE]
    divisors = [1]
    for p in core:
        divisors += [p*d for d in divisors]
    divisors = sorted(divisors)[:-1]
    cut = bisect_right(divisors, 2*START**2)
    seed = divisors[:cut]
    mass = sum(seed)
    reached = 1
    prior = []
    for d in seed:
        prior.append(reached.to_bytes((reached.bit_length()+7)//8, "little"))
        reached |= reached << d
    gap = (((1 << (mass//2+1))-1) & ~reached).bit_length()
    assert (cut, mass, gap) == (93, 1211733, 10738)
    assert gap+END <= mass-gap
    total = mass
    for d in divisors[cut:]:
        assert d <= total-2*gap+1
        total += d

    def seed_subset(value):
        assert gap <= value <= mass-gap
        subset = []
        for i in reversed(range(cut)):
            byte, bit = divmod(value, 8)
            if byte >= len(prior[i]) or not ((prior[i][byte] >> bit) & 1):
                value -= seed[i]
                subset.append(seed[i])
                assert value >= 0
        assert value == 0
        return sorted(subset)

    # Mixed-radix expansion of the absolute excess. Each row uses a disjoint
    # set of proper divisors and leaves an integer for the next prime.
    value = excess
    rows = []
    for p in ps[CORE_SIZE:]:
        residue = value % p
        digit = 0 if residue == 0 else next((d for d in divisors if d%p == residue and d <= value), None)
        if digit is None:
            digit = gap+(value-gap) % p
            row = seed_subset(digit)
        else:
            row = [digit] if digit else []
        rows.append(row)
        value, rem = divmod(value-digit, p)
        assert rem == 0 and value >= 0
    assert gap <= value <= total-gap
    terminal = []
    for d in reversed(divisors[cut:]):
        total -= d
        if gap <= value-d <= total-gap:
            terminal.append(d)
            value -= d
        assert gap <= value <= total-gap
    terminal.extend(seed_subset(value))
    return {"first_prime": START, "last_prime": END, "core_prime_count": CORE_SIZE,
            "rows": rows, "terminal_core_divisors": sorted(terminal)}


def count_bound(ps):
    # One array overestimates reciprocal mass using floor-log weights. The
    # other counts certified small denominators using ceiling-log weights.
    upper = [UNIT]+[0]*BIN
    counts = [1]+[0]*BIN
    for p in ps:
        weight = (p**RESOLUTION).bit_length()-1
        for j in range(BIN, weight-1, -1):
            upper[j] += (upper[j-weight]+p-1)//p
        for j in range(BIN, weight, -1):
            counts[j] += counts[j-weight-1]
    X = 1 << BIN
    for _ in range(RESOLUTION.bit_length()-1):
        X = isqrt(X)
    assert X**RESOLUTION <= 1 << BIN < (X+1)**RESOLUTION
    mass = sum(upper[:BIN])
    count = sum(counts)
    lower = count-1 + (X*(2*UNIT-mass)+UNIT-1)//UNIT
    assert lower == 17078538735321
    print("Threshold",X,"certified denominator count",count,"upper mass numerator",mass,"scale",UNIT)
    return lower


def main():
    ps = primes()
    n = prod(ps)
    sigma = prod(p+1 for p in ps)
    assert len(ps) == 1352 and 10**4857 <= n < 10**4858
    assert sigma > 2*n and sigma//(END+1) < 2*(n//END)
    data = omission_certificate(ps,sigma-2*n)
    path = Path(__file__).with_name("omissions.json")
    path.write_text(json.dumps(data,indent=2)+"\n")
    number = sum(map(len,data["rows"])) + len(data["terminal_core_divisors"])
    print("Primes",len(ps),"decimal digits",4858,"omitted terms",number)
    print("Lower bound on every direct proper-divisor representation",count_bound(ps))


if __name__ == "__main__":
    main()

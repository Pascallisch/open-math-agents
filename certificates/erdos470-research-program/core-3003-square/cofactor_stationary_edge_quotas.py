"""Check divisor witnesses and ordered prime bounds at both ends of the palette."""
import argparse
import csv
import gzip
import json
from array import array
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path


V = 3003**2
Y = 2 * (V - 832)
K = 22021
X = K + 1
WIDTH = 260000
RANGES = [(V + 1, V + WIDTH), (Y - WIDTH, Y)]
ORDERS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
NEXT_ORDER = 53
SCALE = 10**26


def primes(lo, hi):
    sieve = bytearray([1]) * (hi + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(hi) + 1):
        if sieve[p]:
            start = p * p
            sieve[start::p] = bytes((hi - start) // p + 1)
    return [p for p in range(lo, hi + 1) if sieve[p]]


def character(n):
    """The Kronecker symbol (182/n) on positive odd n."""
    assert n > 0 and n % 2
    if gcd(n, 182) != 1:
        return 0
    two = 1 if n % 8 in (1, 7) else -1
    seven = 1 if n % 7 in (1, 2, 4) else -1
    thirteen = 1 if n % 13 in (1, 3, 4, 9, 10, 12) else -1
    return two * seven * thirteen * (-1 if n % 4 == 3 else 1)


def phi(p, m):
    return (p**m - 1) // (p - 1)


def root_witnesses(lo, hi, m, aux):
    witnesses = array('I', [0]) * (hi - lo + 1)
    for ell in aux:
        if ell == m:
            roots = [1]
        elif (ell - 1) % m:
            continue
        else:
            x = 2
            while (z := pow(x, (ell - 1) // m, ell)) == 1:
                x += 1
            roots = [pow(z, j, ell) for j in range(1, m)]
        for root in roots:
            off = (root - lo) % ell
            if off < len(witnesses):
                witnesses[off::ell] = array('I', [ell]) * ((hi - lo - off) // ell + 1)
    return witnesses


def make_cards(csv_path, card_path):
    with open(csv_path) as source:
        base = {int(p): [int(w3), int(w5)] for p, w3, w5 in csv.reader(source)}
    aux = [p for p in primes(3, 50000) if gcd(p, X) != 1 or character(p) != 1]
    for lo, hi in RANGES:
        inputs = primes(lo, hi)
        for p in inputs:
            ws = base[p]
            for j in (0, 1):
                if ws[j] == phi(p, ORDERS[j]):
                    ws[j] = -1
        active = [p for p in inputs if all(base[p])]
        for m in ORDERS[2:]:
            small = root_witnesses(lo, hi, m, aux)
            next_active = []
            for p in active:
                h = phi(p, m)
                d = gcd(h, X)
                w = d if d > 1 else -1 if character(h) != 1 else small[p-lo]
                base[p].append(w)
                if w:
                    next_active.append(p)
            active = next_active
    with gzip.open(card_path, 'wt') as out:
        for p, witnesses in base.items():
            out.write(','.join(map(str, (p, *witnesses))) + '\n')


def check_cards(card_path):
    with gzip.open(card_path, 'rt') as source:
        records = [list(map(int, row)) for row in csv.reader(source)]
    expected = [p for lo, hi in RANGES for p in primes(lo, hi)]
    assert [row[0] for row in records] == expected
    cards = {}
    for p, *line in records:
        assert 2 <= len(line) <= len(ORDERS)
        for m, w in zip(ORDERS, line):
            if not w:
                continue
            h = phi(p, m)
            d = h if w == -1 else w
            assert d > 1 and h % d == 0 and (gcd(X, d) != 1 or character(d) != 1)
        if not all(line[:2]):
            assert len(line) == 2
        else:
            assert all(line[:-1]) and (not line[-1] or len(line) == len(ORDERS))
        cards[p] = line
    return cards


def endpoint_ok(chosen, high):
    if high:
        return K * prod(p*p + p + 1 for p in chosen) < X * prod(p*p for p in chosen)
    bmin = (V + 1)**(2 * len(chosen))
    return K * bmin * prod(chosen) > (X * bmin - 1) * prod(p-1 for p in chosen)


def count_quota(order, passing, rank, high):
    def choose(budget):
        chosen = []
        used = 0
        for p in order:
            if p not in passing:
                if used == budget:
                    continue
                used += 1
            chosen.append(p)
            if len(chosen) == rank:
                return chosen
        raise AssertionError('insufficient certified inputs')

    lo, hi = -1, rank
    assert endpoint_ok(choose(hi), high)
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if endpoint_ok(choose(mid), high):
            hi = mid
        else:
            lo = mid
    return dict(minimum=hi, first_passing_last=choose(hi)[-1],
                last_failing_last=choose(lo)[-1] if lo >= 0 else None)


def ceildiv(n, d):
    return -(-n // d)


def weighted(order, costs, rank, high):
    # n_p closely approximates SCALE * log I(p^e) uniformly for every e >= 2.
    values = [(SCALE*(2*p+1)//(2*p*p), costs[p], p) for p in order]
    assert sum(w == 0 for _, w, _ in values) >= rank
    target_log = sum((Fraction((-1)**(j-1), j*K**j) for j in range(1, 7)), Fraction())
    target = int(target_log*SCALE)
    margin = ceildiv(2*rank*SCALE, V**3) + rank + 5

    def trial(lam):
        # Orient both edges so higher scores are better for the candidate.
        scored = sorted((((-n if high else n) - lam*w, n, p) for n,w,p in values), reverse=True)[:rank]
        score = sum(a for a, n, p in scored)
        bound = ceildiv((-target if high else target) - margin - score, lam)
        return bound, sum(n for a, n, p in scored), scored[-1][2]

    lo, hi = 1, SCALE
    while hi > lo + 1:
        mid = (lo + hi) // 2
        _, total, _ = trial(mid)
        before = total < target if high else total > target
        if before:
            lo = mid
        else:
            hi = mid
    candidates = [(trial(lam)[0], lam, trial(lam)[2]) for lam in (lo, hi)]
    bound, lam, last = max(candidates)
    return dict(weight_bound=bound, lambda_integer=lam, rank_number_last=last,
                target_integer=target, margin_integer=margin,
                total_exponent_lower=2*rank + 2*bound)


def summarize(cards):
    result = {}
    for high in (False, True):
        low, top = RANGES[high]
        order = [p for p in cards if low <= p <= top]
        if high:
            order.reverse()
        costs = {p: (next((m for m,w in zip(ORDERS,cards[p]) if not w), NEXT_ORDER)-3)//2
                 for p in order}
        passes = [{p for p in order if not cards[p][0]},
                  {p for p in order if not all(cards[p][:2])}]
        table = {}
        for rank in ((814,815,816,817,818) if high else (410,411,412)):
            tab = [count_quota(order, s, rank, high) for s in passes]
            row = dict(cubic=tab[0], cubic_or_quintic=tab[1])
            if tab[0]['minimum']:
                row['weighted'] = weighted(order, costs, rank, high)
            table[rank] = row
        result['upper' if high else 'lower'] = dict(count=len(order),
              eligible3=len(passes[0]), eligible3_or_5=len(passes[1]),
              histogram={w: sum(c == w for c in costs.values()) for w in sorted(set(costs.values()))},
              ranks=table)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', metavar='PARI_CSV')
    parser.add_argument('--cards', type=Path, default=Path(__file__).with_name('cofactor-stationary-edge-cards.csv.gz'))
    args = parser.parse_args()
    if args.prepare:
        make_cards(args.prepare, args.cards)
    print(json.dumps(summarize(check_cards(args.cards)), indent=2))

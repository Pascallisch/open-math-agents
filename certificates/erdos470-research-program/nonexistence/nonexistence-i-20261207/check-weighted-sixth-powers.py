"""Small exact controls for the weighted sixth-power estimate."""

from collections import Counter
from fractions import Fraction
from math import gcd, prod


def geometric_sum(p, h):
    return sum(p**j for j in range(h + 1))


def check_residue_graph():
    classes = {
        "X1": (27, 2, 71, ("G1", "G2")),
        "X5": (21, 2, 26, ("G1", "G2")),
        "G1": (12, 4, 22, ("X1", "X1", "X1", "M")),
        "G2": (12, 4, 94, ("X5", "X5", "X5", "M")),
        "D2": (3, 4, 92, ("X1", "X1", "X1", "X5")),
        "D4": (3, 4, 29, ("X1", "X1", "X1", "X5")),
        "M": (4, 6, 61, ("D2", "D2", "D2", "D4", "D4", "D4")),
    }
    position = Counter()
    incoming = Counter()
    rank = sum(c[0] for c in classes.values())
    weight = sum(c[0] * c[1] for c in classes.values())
    sixths = classes["M"][0]
    for donor, (count, height, residue, targets) in classes.items():
        assert gcd(residue, 105) == 1 and len(targets) == height
        for i in range(count):
            product = 1
            seen = set()
            for target in targets:
                target_count, _, target_residue, _ = classes[target]
                vertex = (target, position[target] % target_count)
                assert vertex != (donor, i) and vertex not in seen
                seen.add(vertex)
                position[target] += 1
                incoming[vertex] += 1
                assert target_residue % (height + 1) == 1
                product *= target_residue
            assert product % 105 == geometric_sum(residue, height) % 105
    for name, (count, height, _, _) in classes.items():
        assert all(incoming[name, i] == height for i in range(count))
    assert Fraction(sixths, rank) == Fraction(2, 41)
    assert Fraction(6 * sixths, weight) == Fraction(1, 10)
    print("balanced residue graph", "rank", rank, "valuations", weight,
          "sixth powers", sixths, "all row equations modulo 105 pass")


def check_product(blocks, reverse):
    q = min(blocks)
    assert q >= 83 and max(blocks) <= 2 * q
    primes = list(blocks)
    if reverse:
        primes.reverse()
    rows = {p: geometric_sum(p, h) for p, h in blocks.items()}
    modulus = prod(p**h for p, h in blocks.items())
    index = Fraction(prod(rows.values()), modulus)
    assert index < Fraction(3, 2) and index**4 < 5
    outputs = {p: [] for p in primes}
    incoming = Counter()
    residuals = rows.copy()
    B = 1
    k = 0
    for target in primes:
        for donor in primes:
            while incoming[target] < blocks[target] and residuals[donor] % target == 0:
                outputs[donor].append(target)
                residuals[donor] //= target
                incoming[target] += 1
        missing = blocks[target] - incoming[target]
        k += missing
        B *= target**missing
    assert B == index.denominator
    short = {p for p in primes if len(outputs[p]) < blocks[p]}
    assert k == sum(blocks[p] - len(outputs[p]) for p in primes)
    assert all(len(outputs[p]) <= blocks[p] for p in primes)
    assert prod(residuals[p] for p in primes if p not in short) <= (
        2**sum(blocks[p] for p in short) * index
    )
    marked = {p for p in primes if blocks[p] <= 4 and (p in short or residuals[p] > 1)}
    f2 = sum(blocks[p] == 2 for p in marked)
    f4 = sum(blocks[p] == 4 for p in marked)
    good = {p for p in primes if blocks[p] == 4 and p not in marked and p % 3 == 1}
    bad = {p for p in primes if blocks[p] == 4 and p not in marked and p % 3 == 2}
    squares = {p for p in primes if blocks[p] == 2 and p not in marked}
    sixths = {p for p in primes if blocks[p] == 6}
    for p in good:
        assert any(v in marked or v in sixths for v in outputs[p])
    for p in primes:
        if p not in sixths:
            assert not bad.intersection(outputs[p])
        if blocks[p] == 2:
            assert not squares.intersection(outputs[p])
    assert 4*f2 + 9*f4 < 27*k
    assert 4*len(blocks) <= 165*k + 82*len(sixths)
    assert sum(blocks.values()) <= 110*k + 60*len(sixths)
    assert modulus**3 <= B**385 * prod(p**(6*35) for p in sixths)
    return k, sum(incoming.values())


assert 2**16 < 5**7 and 3**9 > 5**4 and 166**2 < 5*81**2
check_residue_graph()
examples = (
    {89: 4, 107: 2, 127: 2, 131: 6},
    {101: 6, 103: 4, 109: 6, 113: 4, 137: 4, 149: 2},
)
for example in examples:
    result = check_product(example, False)
    assert result == check_product(example, True)
    print("genuine blocks", sorted(example.items()), "denominator valuations", result[0],
          "internally received valuations", result[1])

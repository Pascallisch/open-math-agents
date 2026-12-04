"""Independent scan from the most significant digit, using an exact upper bound."""
from collections import deque
from functools import cache
from math import gcd, isqrt


def top_down(core, prime):
    assert core % 2 and prime > 2 and gcd(core, prime) == 1
    assert all(prime % j for j in range(2, isqrt(prime) + 1))
    top_sums = {0}
    for divisor in range(1, core):
        if core % divisor == 0:
            top_sums |= {v + divisor for v in top_sums}
    upper = max(top_sums)
    total = upper + core
    assert total >= prime - 1
    all_sums = top_sums | {v + core for v in top_sums}
    max_debt = total // (prime - 1)
    all_debts = range(max_debt + 1)
    queue = deque()
    visited = set()

    def visit(state):
        if state not in visited:
            visited.add(state)
            queue.append(state)

    for high in range(upper + max_debt + 1):
        deficits = tuple(d for d in all_debts if high - d in top_sums)
        visit((deficits, min(0, upper - high), high % 12))

    @cache
    def one_debt(v):
        row = []
        for digit in range(prime):
            value = prime * v + digit
            possibilities = range(max(0, value - total), min(max_debt, value) + 1)
            row.append(frozenset(d for d in possibilities if value - d in all_sums))
        return row

    @cache
    def transitions(deficits):
        if not deficits:
            return [()] * prime
        return [tuple(sorted(frozenset.union(*states)))
                for states in zip(*(one_debt(v) for v in deficits))]

    while queue:
        deficits, margin, residue = queue.popleft()
        if margin == 0 and residue == 6 and 0 not in deficits:
            return False, len(visited)
        following = transitions(deficits)
        for digit, new_deficits in enumerate(following):
            new_margin = min(0, prime * margin + total - digit)
            if new_margin >= -max_debt:
                visit((new_deficits, new_margin, (prime * residue + digit) % 12))
    return True, len(visited)


if __name__ == "__main__":
    for h, p in [(15, 7), (105, 11), (105, 13), (1155, 1151),
                 (1155, 1153), (1155, 1163)]:
        ok, count = top_down(h, p)
        assert ok == (p < 1153)
        print(h, p, ok, count)

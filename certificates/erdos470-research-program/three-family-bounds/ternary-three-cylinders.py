"""Finite directed-graph and rational-moment certificates for three ternary rays."""
from fractions import Fraction
from math import isqrt


def carry_graph(a):
    digits = (0, 1, a, a + 1)
    states = [frozenset([0])]
    index = {states[0]: 0}
    rows = []
    for state in states:
        row = []
        for j in range(3):
            dest = frozenset((c + d - j) // 3 for c in state for d in digits
                             if (c + d - j) % 3 == 0)
            if dest not in index:
                index[dest] = len(states)
                states.append(dest)
            row.append(index[dest])
        rows.append(row)
    # A permanent state and all of its descendants accept (contain carry 0).
    unsafe = {s for s, carries in enumerate(states) if 0 not in carries}
    pred = [[] for _ in states]
    for s, row in enumerate(rows):
        for dest in row:
            pred[dest].append(s)
    stack = list(unsafe)
    while stack:
        for prev in pred[stack.pop()]:
            if prev not in unsafe:
                unsafe.add(prev)
                stack.append(prev)
    return rows, unsafe


def components(rows, vertices):
    """Kosaraju's two passes. Preserve digit multiplicities separately in rows."""
    forward = {v: [w for w in rows[v] if w in vertices] for v in vertices}
    reverse = {v: [] for v in vertices}
    for v, dests in forward.items():
        for w in dests:
            reverse[w].append(v)

    finish = []
    seen = set()
    for start in vertices:
        if start in seen:
            continue
        seen.add(start)
        stack = [(start, iter(forward[start]))]
        while stack:
            v, edges = stack[-1]
            w = next(edges, None)
            if w is None:
                finish.append(v)
                stack.pop()
            elif w not in seen:
                seen.add(w)
                stack.append((w, iter(forward[w])))

    seen.clear()
    for start in reversed(finish):
        if start in seen:
            continue
        group = {start}
        seen.add(start)
        stack = [start]
        while stack:
            for w in reverse[stack.pop()]:
                if w not in seen:
                    seen.add(w)
                    group.add(w)
                    stack.append(w)
        yield group


def binary_components(rows, unsafe):
    pending = list(components(rows, unsafe))
    while pending:
        group = pending.pop()
        live = {v for v in group if sum(w in group for w in rows[v]) >= 2}
        if live == group:
            yield group
        elif live:
            pending.extend(components(rows, live))


def solve(coeff, rhs):
    """Exact Gaussian elimination, with input and output column vectors."""
    n = len(rhs)
    A = [list(map(Fraction, row)) + [Fraction(y)] for row, y in zip(coeff, rhs)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if A[i][j])
        A[pivot], A[j] = A[j], A[pivot]
        for i in range(j + 1, n):
            if not A[i][j]:
                continue
            scale = A[i][j] / A[j][j]
            for k in range(j, n + 1):
                A[i][k] -= scale * A[j][k]
    x = [0] * n
    for i in reversed(range(n)):
        x[i] = (A[i][n] - sum(A[i][j] * x[j] for j in range(i + 1, n))) / A[i][i]
    return x


def slope_squares(rows, group):
    states = sorted(group)
    pos = {v: i for i, v in enumerate(states)}
    edges = [[(d, pos[w]) for d, w in enumerate(rows[v]) if w in group]
             for v in states]
    assert all(len(row) == 2 for row in edges)
    n = len(states)

    def matrix(factor):
        mat = [[0] * n for _ in range(n)]
        for i, row in enumerate(edges):
            mat[i][i] = 2
            for _, dest in row:
                mat[i][dest] -= factor
        return mat

    mu = solve(matrix(3), [sum(d for d, _ in row) for row in edges])
    second = solve(matrix(9), [sum(d*d + 6*d*mu[w] for d, w in row) for row in edges])
    results = {-32 * (v - u*u) for u, v in zip(mu, second)}
    assert all(r.denominator % 3 for r in results)
    return tuple(sorted(results))


def odd_square(r):
    return r.denominator == 1 and r > 0 and r.numerator % 2 and isqrt(r.numerator)**2 == r


def certificate(a):
    rows, unsafe = carry_graph(a)
    kernels = sorted((len(group), slope_squares(rows, group))
                     for group in binary_components(rows, unsafe))
    assert all(not odd_square(r) for _, values in kernels for r in values)
    text = ", ".join(f"{s}({','.join(map(str, vals))})" for s, vals in kernels)
    print(a, len(rows), len(unsafe), text, flush=True)


if __name__ == "__main__":
    import sys
    choices = map(int, sys.argv[1:]) if len(sys.argv) > 1 else (
        a for a in range(5, 68, 2) if a % 3)
    print("first coefficient; masks; unsafe masks; surviving component sizes(slope squares)")
    for a in choices:
        certificate(a)

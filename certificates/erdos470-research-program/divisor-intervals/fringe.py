"""Exact eventual interval criterion. Inputs are a prime p and a coprime positive h."""
from collections import deque
from fractions import Fraction
from math import gcd, isqrt


def divisors(h):
    low = [d for d in range(1, isqrt(h) + 1) if h % d == 0]
    return low + [h // d for d in reversed(low) if d * d < h]


def digit_sums(ds):
    sums = {0}
    for b in ds:
        sums |= {v + b for v in sums}
    return sorted(sums)


def grid_conductor(p, ds):
    """Read base-p digits from low to high. None denotes infinitely many gaps."""
    digits = digit_sums(ds)
    # Singleton carry transitions are reused when building the subset automaton.
    cache = {}
    def step(carry, r):
        key = (carry, r)
        if key not in cache:
            cache[key] = frozenset((carry+d-r)//p for d in digits if (carry+d-r)%p == 0)
        return cache[key]

    start = frozenset((0,))
    states = [start]
    index = {start:0}
    edges = []
    for state in states:
        row = []
        for r in range(p):
            nxt = frozenset().union(*(step(c, r) for c in state))
            if nxt not in index:
                index[nxt] = len(states)
                states.append(nxt)
            row.append(index[nxt])
        edges.append(row)

    # A canonical positive integer ends in a nonzero most significant digit.
    terminals = {i:max(r for r in range(1,p) if 0 not in states[row[r]])
                 for i,row in enumerate(edges)
                 if any(0 not in states[row[r]] for r in range(1,p))}
    reverse = [set() for _ in states]
    for i,row in enumerate(edges):
        for j in row:
            reverse[j].add(i)
    live = set(terminals)
    todo = list(live)
    while todo:
        for i in reverse[todo.pop()]:
            if i not in live:
                live.add(i)
                todo.append(i)
    if 0 not in live:
        return 0, len(states)
    # A cycle in the live subgraph yields missing words of unbounded length.
    successors = {i:{j for j in edges[i] if j in live} for i in live}
    todo = deque(i for i,js in successors.items() if not js)
    maximum = {}
    while todo:
        i = todo.popleft()
        best = terminals.get(i, -1)
        for r,j in enumerate(edges[i]):
            if j in live:
                best = max(best, r + p * maximum[j])
        maximum[i] = best
        for parent in reverse[i] & live:
            successors[parent].remove(i)
            if not successors[parent]:
                todo.append(parent)
    if len(maximum) != len(live):
        return None, len(states)
    return maximum[0]+1, len(states)


def shapes(p, h, proper):
    """c and exact limiting mass of smaller divisors, normalized by p^a."""
    ds = divisors(h)
    levels = set()
    for d in ds:
        c = Fraction(d)
        while c >= p:
            if not (proper and c == h):
                levels.add(c)
            c /= p
    for c in sorted(levels):
        mass = Fraction(0)
        for b in ds:
            first = Fraction(b)
            while first >= c:
                first /= p
            mass += first * p / (p-1)
        yield c,mass


def classify(p, h):
    assert p >= 2 and len(divisors(p)) == 2 and h >= 1 and gcd(p,h) == 1
    conductor, state_count = grid_conductor(p, divisors(h))
    def defects(proper):
        return [(c,mass) for c,mass in shapes(p,h,proper) if mass <= c]
    return conductor,state_count,defects(True),defects(False)


if __name__ == '__main__':
    for p,h in [(2,1),(3,1),(3,5),(3,35),(3,55),(3,65),(3,175),(3,245),
                (3,275),(3,325),(5,21),(5,39),(7,15),(7,45),(7,165)]:
        f,states,prop,full = classify(p,h)
        print(p,h,'conductor',f,'states',states,'failing proper/full shapes',
              [str(x) for x,_ in prop],[str(x) for x,_ in full])

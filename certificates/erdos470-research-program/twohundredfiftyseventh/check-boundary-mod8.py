"""Exact finite verification of unbounded reciprocal-zero index exclusions."""

from math import lcm


def F(i, e):
    return (1, 3, 4, 3 + e, 1) if i % 2 else (1, -3 - e, 4, -3, 1)


def step(state, e):
    a, b, c, i = state
    tail = sum(
        coefficient * (-1)**(k+j) * b**j * c**(3-k+j)
        for k, coefficient in enumerate(F(i+1, e)) if k
        for j in range(k) if (k, j) != (4, 0)
    )
    return b, c, (c**3 * (1 + a*b) + tail) % 8, 1-i


def cycle(i, t, e):
    prev = sum(coefficient*t**(k-1) for k, coefficient in enumerate(F(i-1, e)) if k) % 8
    start = (0, t, prev, i)
    states = [start]
    s = step(start, e)
    while s != start:
        assert s not in states, 'A preperiod was not expected'
        states.append(s)
        s = step(s, e)
    return states


def possibilities(m, d, e, cycles, omit_seven):
    out = []
    for t in range(8):
        states = cycles[m % 2, t]
        z, y, P, _ = states[(m-2) % len(states)]
        p = (P-1) % 8
        q = (P * (y*y + (3+e)*y + 4 - P*z) - p-y-(3+e)) % 8
        H = d*(p-y) % 8
        if p % 2 and q % 2 and H % 2 and z % 2 and (not omit_seven or H != 7):
            out.append((t, H))
    return out


expected_extra = {
    (1, 1): (3,),
    (5, 1): (13,),
    (5, 3): (5,),
    (5, 5): (3, 13),
    (5, 7): (5,),
}
for e in (1, 3, 5, 7):
    cycles = {(i, t): cycle(i, t, e) for i in (0, 1) for t in range(8)}
    L = lcm(*(len(s) for s in cycles.values()))
    assert L == 48
    for d in (1, 3, 5, 7):
        actual = {m % L for m in range(3, 3+L) if not possibilities(m, d, e, cycles, d % 4 == 1)}
        extra = expected_extra.get((d, e), ())
        expect = {m for m in range(L) if m % 4 == 2 or m % 16 in extra}
        assert actual == expect
        if extra:
            print('d mod 8', d, 'e mod 8', e, 'additional forbidden m mod 16', *extra)
    if e == 7:
        for m in (5, 21, 37):
            assert possibilities(m, 5, 7, cycles, False) == [(0,7), (2,7), (4,7), (6,7)]
        assert possibilities(4, 5, 7, cycles, True) == [(0,1), (2,3), (4,5)]
print('All 64 modular starts are periodic. All 16 parameter cells and 48 index residues checked.')

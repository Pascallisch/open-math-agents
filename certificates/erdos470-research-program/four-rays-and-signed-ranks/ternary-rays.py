"""Unbounded third-ray certificates and the precise finite-digit transitions."""
from collections import deque


def step(carries, digit, a):
    return frozenset((carry + digit + coin) // 3
                     for carry in carries for coin in (0, 1, a, a + 1)
                     if (carry + digit + coin) % 3 == 0)


def verify_fixed(a):
    bound = (a + 3) // 2
    terminal = {1, 2}
    while True:
        enlarged = terminal | {c for c in range(bound + 1)
                                if step({c}, 0, a) & terminal}
        if enlarged == terminal:
            break
        terminal = enlarged
    # The units digit of b is 1. The parity of b is the parity of its digit sum.
    # A prefix ending in zero is legitimate too: leading zeros can simply be read.
    first = (step({0}, 1, a), 1)
    seen = {first}
    queue = deque([first])
    while queue:
        states, parity = queue.popleft()
        assert states and max(states) <= bound
        if parity and not states & terminal:
            raise AssertionError((a, states))
        for digit in range(3):
            item = (step(states, digit, a), (parity + digit) % 2)
            if item not in seen:
                seen.add(item)
                queue.append(item)
    return len(seen), sorted(terminal)


if __name__ == "__main__":
    for fixed in (7, 19, 31, 43, 67):
        states, good = verify_fixed(fixed)
        print(fixed, "reachable masks with parity", states, "zero-input basin", good)

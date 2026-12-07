"""Small-divisor support of the quadratic H at a prescribed even g."""
from functools import cache
from math import isqrt


@cache
def factors(n):
    result = []
    r = 2
    while r <= isqrt(n):
        if n % r == 0:
            a = 0
            while n % r == 0:
                n //= r
                a += 1
            result.append((r, a))
        r = 3 if r == 2 else r + 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


def valuation(n, r):
    a = 0
    while n % r == 0:
        n //= r
        a += 1
    return a, n


def square_mod_power(n, r, a):
    """r odd; use the unit square criterion including its zero residue."""
    if n == 0:
        return True
    k, unit = valuation(n, r)
    return k >= a or (k % 2 == 0 and pow(unit, (r - 1) // 2, r) == 1)


def admissible_height(g, r, a):
    delta = (g - 1)**2 - 4
    k, unit = valuation(delta, r)
    if not square_mod_power(delta, r, a):
        return False
    if k % 2 == 0 and pow(unit, (r - 1)//2, r) == 1:
        return True  # arbitrarily deep roots; retain until stronger evidence
    for c in range(a, k + 1):
        if c < k and c % 2:
            continue
        block = (r**(c + 1) - 1) // (r - 1)
        if block % 4 == 0:
            continue
        if all(l == 2 or (g % l and square_mod_power(g*(g - 4), l, v))
               for l, v in factors(block)):
            return True
    return False


def menus(g):
    assert g >= 2 and g % 2 == 0
    E = 2*g
    delta = (g - 1)**2 - 4
    physical = [d for d in range(1, E + 1, 2)
                if all(square_mod_power(delta, r, a) for r, a in factors(d))]
    filtered = [d for d in physical if
                all(admissible_height(g, r, a) for r, a in factors(d))]
    return physical, filtered


def witness(menu, E):
    partial = {0: ()}
    for d in menu:
        for s, v in list(partial.items()):
            if s + d <= E:
                partial.setdefault(s + d, v + (d,))
    return partial.get(E)


if __name__ == '__main__':
    for g in range(2, 26, 2):
        physical, filtered = menus(g)
        print(f'E={2*g}: physical={physical}, under equality subset of {filtered};',
              'physical witness', witness(physical, 2*g), 'filtered witness', witness(filtered, 2*g))
    for g in range(2, 82, 2):
        physical, filtered = menus(g)
        for d in range(1, 2*g+1, 2):
            assert (d in physical) == any((t*t+(1-g)*t+1) % d == 0 for t in range(d))
        assert set(filtered) <= set(physical)
    print('Direct modular root enumeration agrees for every even g from 2 to 80.')

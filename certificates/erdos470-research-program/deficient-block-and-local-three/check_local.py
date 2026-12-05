"""Compare the classification to enumerated product residues. Python 3 stdlib."""
from itertools import combinations_with_replacement
from math import prod


def evaluate(xs):
    return prod(x + 1 for x in xs) - 2 * prod(xs) - 2


def accepts(cs, m, fixed_three=False):
    base = 3**m
    if fixed_three or any(x % 3 == 2 for x in cs):
        return evaluate(cs) % base == 0
    scale = 1
    while scale < base and all((x-1) % (3*scale) == 0 for x in cs):
        scale *= 3
    if scale == base:
        return (2**len(cs)-4) % (base*base) == 0
    return evaluate(cs) % (base*scale) == 0


def check_boxes(k, m, fixed_three):
    """Enumerate every lifted unit multiset. Test the all-ones ball deeper if needed."""
    low, high = 3**m, 3**(m+1)
    values = [v for v in range(1, high) if v % 3]
    fresh = k - int(fixed_three)
    prefix = (3,) if fixed_three else ()
    hit = set()
    for xs in combinations_with_replacement(values, fresh):
        if evaluate(prefix + xs) % high == 0:
            hit.add(tuple(sorted(x % low for x in xs)))
    if m == 2 and not fixed_three:
        deep = (1,)*fresh
        any_deep = any(evaluate(xs) % (low*low) == 0
                       for xs in combinations_with_replacement(range(1,low*low,low), fresh))
        if not any_deep:
            hit.discard(deep)
    lows = [v for v in range(1, low) if v % 3]
    count = 0
    for cs in combinations_with_replacement(lows, fresh):
        assert ((cs in hit) == accepts(prefix + cs, m, fixed_three)), (k, m, cs)
        count += 1
    return count


def isprime(n):
    return n >= 2 and all(n % j for j in range(2, 1+int(n**0.5)))


def prime_control():
    start = [13, 31, 67, 103, 139, 157, 193]
    high = 3**8
    p = next(n for n in range(4, 2000000, 9)
             if n not in start and isprime(n) and evaluate(start+[n]) % high == 0)
    xs = start+[p]
    assert all(isprime(x) and x%9==4 for x in xs) and len(set(xs))==8
    n = prod(xs)
    print("local prime control",xs,"N",n,"F",evaluate(xs),"modulus",high)
    assert evaluate(xs) != 0


if __name__ == '__main__':
    counts = {(m,f):sum(check_boxes(k,m,f) for k in range(3,9))
              for m in (1,2) for f in (False,True)}
    print("all residue multisets (m, fixed 3)", counts)
    prime_control()

"""Complete compatible-six-coin test for the 3 | E squarefree, coprime branch."""
from itertools import combinations
from math import isqrt, prod
from pathlib import Path

def factors(n):
    out = []
    for p in range(2, isqrt(n)+1):
        if n % p == 0:
            n //= p
            if p % 6 != 1 or n % p == 0:
                return None
            out.append(p)
    if n > 1:
        if n % 6 != 1:
            return None
        out.append(n)
    return tuple(out)

coins = [(d, fs) for d in range(1, 241, 6) if (fs := factors(d)) is not None]
assert sum(range(1, 68, 6)) == 408 > 240
assert sum(d for d,_ in coins[:5]) == 71
survivors = {}
for e in range(6, 241, 12):
    fitted = set()
    for s in combinations([x for x in coins if x[0] <= e-71], 6):
        if sum(d for d,_ in s) != e:
            continue
        ps = sorted({p for _,fs in s for p in fs})
        if any(e%p==0 for p in ps) or any((q+1)%p==0 for p,q in combinations(ps,2)):
            continue
        fitted.add(prod(ps))
    survivors[e] = sorted(fitted)
    print(e, sorted(fitted))
assert [e for e in survivors if survivors[e]] == [174,198,210,222,234]
# Cross-check with Duet's direction of construction using the independent full antichains.
for line in Path(__file__).with_name('antichains-complete.txt').read_text().splitlines():
    e, c, *entries = map(int, line.split())
    if e not in survivors:
        continue
    assert c == len(entries) and e < 174
    for a in entries:
        fs = factors(a)
        assert fs is None or any(e%p==0 for p in fs) or any((q+1)%p==0 for p,q in combinations(fs,2))
print('All through E=160 independently agree with the full L_E antichains')

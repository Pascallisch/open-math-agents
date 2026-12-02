"""Independently verify seed coverage in Duet's finite gcd-three dataset."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import prod
from candidates import candidates

@cache
def profile(seed):
    s = prod(seed)
    divs = [1]
    for p in seed:
        divs += [d*p for d in divs]
    divs.remove(s)
    reach, T, gap = 1, 0, 1
    for d in sorted(divs):
        # The two translates either overlap or leave a joining gap d-T.
        gap = max(gap, d-T)
        reach |= reach << d
        T += d
    half = (1 << (T//2+1)) - 1
    L = (half & ~reach).bit_length()
    # Only small excess values below L need the actual bits.
    return T,L,gap,reach & ((1 << L)-1)

def covered(factors, seed):
    n = prod(factors)
    sigma = prod(q+1 for q in factors)
    E = sigma - 2*n
    others = sorted(set(factors).difference(seed))
    T,L,g,small = profile(seed)
    if L > prod(seed):
        return False
    if prod(q+1 for q in others) >= 2*prod(others):
        return False
    for q in others:
        if q*g > T-2*L+1:
            return False
        T *= q+1
    return L <= E <= T-L or 0 <= E < L and ((small >> E) & 1) == 1

def main(bound):
    rows=list(candidates())
    original = [[covered(row,seed) if set(seed).issubset(row) else False
                 for seed in [(3,5,7),(3,5,7,11)]] for row in rows]
    print('rows, 105, 1155, either:',len(rows),sum(r[0] for r in original),sum(r[1] for r in original),sum(any(r) for r in original))
    table = {}
    for i,row in enumerate(rows):
        for k in range(3,6):
            for rest in combinations(row[1:],k-1):
                seed = (3,)+rest
                if prod(seed)<=bound and covered(row,seed):
                    table.setdefault(seed,set()).add(i)
    missing=set(range(len(rows)))
    while table and missing:
        seed = min(table, key=lambda x:(-len(table[x]&missing), prod(x)))
        newly=table.pop(seed)&missing
        if not newly:
            break
        missing-=newly
        print('seed',prod(seed),seed, 'new',len(newly),'remaining',len(missing))
    if bound == 1_000_000:
        assert not missing and len(rows) == 5431
        assert sum(any(r) for r in original) == 3959
        seed = (3,5,11,13)
        T,L,g,small = profile(seed)
        extras = [r for r,old in zip(rows,original) if not any(old) and set(seed) <= set(r) and covered(r,seed)]
        assert (T,L,g) == (1887,11,2) and small & (1 << 6)
        assert len(extras) == 970 and all(7 not in r for r in extras)
        print('2145 seed, first prime <= 933: 970 beyond original two families, all without factor 7')
    print('uncovered examples:',[rows[i] for i in sorted(missing)[:12]])
    print('full coverage:',not missing)

if __name__=='__main__':
    import sys
    main(int(sys.argv[1]) if len(sys.argv)>1 else 1000000)

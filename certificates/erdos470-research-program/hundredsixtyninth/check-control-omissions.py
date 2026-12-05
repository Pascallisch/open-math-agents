"""Build and directly verify proper-divisor omission certificates for split controls."""
import json
from itertools import product
from math import prod

cases = [(2399,286243),(2579,16603),(2687,16603),(2693,16603),(2729,16603)]
rows = []
for s,q in cases:
    fs = [(3,1),(5,2),(7,4),(89,2),(97,4),(71,2),(s,2),(q,1)]
    powers = [[p**j for j in range(e+1)] for p,e in fs]
    ds = sorted(prod(row) for row in product(*powers))
    n = ds.pop()
    excess = sum(ds) - n
    assert excess > 14
    small = [d for d in ds if d <= 1000]
    total, lo = sum(small), 92
    history = [1]
    for d in small:
        bits = history[-1]
        history.append(bits | (bits << d))
    mask = (1 << (total-2*lo+1)) - 1
    assert (history[-1] >> lo) & mask == mask
    coins, stages = [], [total]
    for d in ds[len(small):]:
        if d > excess-lo or d > stages[-1]-2*lo+1:
            break
        coins.append(d)
        stages.append(stages[-1]+d)
    assert stages[-1]-lo >= excess
    t, witness = excess, []
    for d,v in zip(reversed(coins),reversed(stages[:-1])):
        if lo <= t-d <= v-lo:
            t -= d
            witness.append(d)
        else:
            assert lo <= t <= v-lo
    for i,d in reversed(list(enumerate(small))):
        if not (history[i] >> t) & 1:
            t -= d
            witness.append(d)
    assert t == 0
    assert len(witness) == len(set(witness))
    assert all(0<d<n and n%d==0 for d in witness)
    assert sum(witness) == excess
    assert sum(ds) - sum(witness) == n
    rows.append(dict(s=s,q=q,n=str(n),excess=str(excess),proper_omissions=sorted(witness)))
print(json.dumps(rows, indent=2))

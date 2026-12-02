"""A proper-divisor subset interval and maximum ordering gap for a small seed."""
from functools import lru_cache


@lru_cache(None)
def seed(base):
    ds=[1]
    for p,power in base:
        original=ds.copy()
        q=p
        while q<=power:
            ds.extend(v*q for v in original)
            q*=p
    ds.sort()
    b=ds[-1];ds.pop()
    total=gap=0;bits=1;margin=None
    for d in ds:
        if margin is not None and d>total-2*margin+1:break
        gap=max(gap,d-total)
        total+=d
        if margin is None:
            if total>100000:raise ValueError('initial base')
            bits |= bits<<d
            if total>=400:
                missing=((~bits)&((1<<(total//2+1))-1)).bit_length()
                if total-2*missing+1>=4*d:margin=missing
    if margin is None:raise ValueError('no margin')
    return b,total,margin,gap

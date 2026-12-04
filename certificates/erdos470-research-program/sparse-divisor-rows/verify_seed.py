"""Small exact checks of the two-coprime-progressions seed and uniform inequalities."""
from math import comb, factorial, gcd, isqrt

def primes_in_shell(y):
    return [p for p in range(y,2*y) if all(p%d for d in range(2,isqrt(p)+1))]

def peel(pool, k):
    remaining = pool[:]
    blocks = []
    for _ in range(k):
        sums = 1
        chosen, residual = [], []
        for p in remaining:
            shifted = sums << p
            if sums & shifted:
                residual.append(p)
            else:
                chosen.append(p)
                sums |= shifted
        blocks.append(chosen)
        remaining = residual
    x = remaining[0]
    for block in blocks:
        # A collision after adding x gives a signed expression in the chosen primes.
        reps = {0:0}
        for i,p in enumerate(block):
            add = {v+p:mask|(1<<i) for v,mask in reps.items()}
            assert reps.keys().isdisjoint(add)
            reps.update(add)
        t = next(v for v in reps if v+x in reps)
        pos,neg = reps[t+x], reps[t]
        assert x == sum(p*(((pos>>i)&1)-((neg>>i)&1)) for i,p in enumerate(block))
    return x, blocks

def check_glue():
    for a in range(2,25):
        for b in range(2,25):
            width = a*(3*b+5)
            sums = {i+j*b for i in range(0,width+1,a) for j in range(a)}
            covered = all(v in sums for v in range((a-1)*b,width+1))
            assert covered == (gcd(a,b)==1)
    print('all 529 ordered pairs of steps through 24, including noncoprime failures')

def check_parameters():
    # v represents ceil(log Y); use exact integer majorants for Y and 2^t.
    for v in (256,512,1024,2048):
        m = 10000*v*v
        t = v//8
        y_upper = 3**v
        assert comb(m//2-t-1,t)>10*2**(t+1)*y_upper
        assert comb(40*v,v)>2*y_upper
        assert comb(m//4,2*v)>2**(16*v+1)*y_upper
        s = m//2
        assert s>64*(v+2)
        for h in (1,2,t):
            assert s**h>32**h*factorial(h)
    print('uniform exchange, progression, widening and row inequalities at four scales')

if __name__=='__main__':
    ps = primes_in_shell(5000)
    x,bx = peel(ps[::2],5)
    y,by = peel(ps[1::2],5)
    flat = [p for block in bx+by for p in block]
    assert x!=y and gcd(x,y)==1 and len(set(flat))==len(flat)
    assert x not in flat and y not in flat
    print('two genuine shell primes with five disjoint signed expansions each',x,y)
    check_glue()
    check_parameters()

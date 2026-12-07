"""Exhaust both orders on the specified H. NumPy only filters small exact residues."""
from math import gcd, isqrt, prod
import numpy as np

V_blocks = [(3, 2), (5, 1), (7, 1), (317, 4), (967, 1), (991, 1), (997, 1),
            (1033, 1), (1051, 1), (1087, 1), (1951, 1), (68311, 1), (173592403, 1)]
V = prod(p**a for p, a in V_blocks)
S = prod(sum(p**j for j in range(a + 1)) for p, a in V_blocks)
x = 88494327859513
U = 100088415978312721
primes = [p for p in range(2, 322) if all(p % d for d in range(2, isqrt(p) + 1))]

def local_filters(H, A, E, C, M, variable):
    # z is always the singleton and y the squared base. Both exceed every sieve prime.
    J0, J1 = (2*H*C + E)//A, 2*H*M//A
    assert A*J0 == 2*H*C+E and A*J1 == 2*H*M
    filters = []
    for ell in primes:
        allowed = set()
        for y in range(1, ell):
            layer = y*y+y+1
            if variable == 'singleton':
                # z*[2H y² - A layer] = A layer - E.
                slope = (2*H*y*y-A*layer) % ell
                intercept = (E-A*layer) % ell
            else:
                # (y²+y+1)[(C+kM)+y²] = (J0+kJ1)y².
                slope = (layer*M-J1*y*y) % ell
                intercept = (layer*(C+y*y)-J0*y*y) % ell
            if slope:
                allowed.add(-intercept*pow(slope, -1, ell) % ell)
            elif not intercept:
                allowed.update(range(ell))
        if variable == 'singleton':
            allowed.discard(0)
        else:
            allowed = {k for k in allowed if (C+k*M)%ell}
        if len(allowed) < ell:
            filters.append((ell, sorted(allowed)))
    return filters

def survive(lo, hi, filters):
    """All endpoints are inclusive. Offset the wheel to avoid int64 overflow near T."""
    if lo > hi:
        return []
    width = hi-lo+1
    wheel = 1
    residues = np.array([0], dtype=np.int64)
    later = []
    for p, allowed in sorted(filters, key=lambda t: (len(t[1])/t[0], t[0])):
        if not allowed:
            return []
        table = np.zeros(p, dtype=bool)
        table[[(a-lo)%p for a in allowed]] = True
        if p < 100 and wheel*p <= 4_000_000:
            expanded = (residues[:, None] + wheel*np.arange(p, dtype=np.int64)).ravel()
            residues = expanded[table[expanded % p]]
            wheel *= p
        else:
            later.append((p, table))
    survivors = []
    assert width < 2**45
    chunk = max(1, 500_000 // max(1, len(residues)))
    windows = (width+wheel-1)//wheel
    for start in range(0, windows, chunk):
        offsets = np.arange(start, min(start+chunk,windows),dtype=np.int64)*wheel
        group = (offsets[:, None] + residues).ravel()
        group = group[group < width]
        for p, table in later:
            group = group[table[group % p]]
            if not len(group):
                break
        survivors.extend(lo+int(n) for n in group)
    return sorted(survivors)

def cofactor_at(H, A, E):
    g = gcd(2*H, A)
    if E % g:
        return None
    M = A//g
    C = ((-E//g)*pow(2*H//g, -1, M)) % M
    return C, M

def examine(b, H, A, E, C, M, larger_square):
    T = 2*H//(2*H-A)
    Z = (1_000_000_000 if b==1 else 100_000) if larger_square else 10_000
    if larger_square:
        near = survive(T+1, T+Z, local_filters(H,A,E,C,M,'singleton'))
        # Every near solution would give a square quadratic discriminant.
        for z in near:
            d = 2*H*z - A*(z+1)
            v = A*(z+1)
            disc = v*v + 4*d*(v-E)
            assert disc >= 0 and isqrt(disc)**2 != disc, (b,E,z)
        cap = (8*U**5-1)//(Z*Z)
    else:
        # No primality assumption is needed for these divisibility failures.
        near = []
        for y in range(T+1,T+Z+1):
            v = A*(y*y+y+1)
            den = 2*H*y*y-v
            if den>0 and (v-E)%den==0:
                near.append(y)
        assert not near, (b,E,near)
        cap = (8*U**4-1)//Z
    end = (cap-C)//M
    far = survive(0,end,local_filters(H,A,E,C,M,'index'))
    print('height', b, 'E', E, 'square', 'larger' if larger_square else 'smaller',
          'near range length', Z, 'near arithmetic survivors', len(near),
          'far indices', max(0,end+1), 'far modular survivors', len(far), flush=True)
    assert not far, (b,E,far[:10])

def verify():
    # Validate the positive, strict G_b divisibility cutoff.
    assert sum(x**i for i in range(11)) > 2*V*(50*U**5)+942*x
    live = []
    for b in range(1,10):
        H = V*x**b
        A = S*sum(x**i for i in range(b+1))
        d = 2*H-A
        assert d>0 and 2*H < U*d
        f = 2*H % d
        assert d < 2*f and 5*f < 3*d
        for E in (630,942):
            pair = cofactor_at(H,A,E)
            if pair is None:
                continue
            C,M = pair
            for larger, cap in ((False,20*U**4),(True,50*U**5)):
                if C<cap:
                    live.append((b,E,larger))
                    examine(b,H,A,E,C,M,larger)
    assert live == [(1,630,False),(1,630,True),(1,942,False),(1,942,True),(2,630,True)]

if __name__ == '__main__':
    verify()

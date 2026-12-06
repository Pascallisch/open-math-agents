"""Independent check via the two modular square roots at each actual base."""
from math import isqrt

B = 200000000000000
L = 10**28
XMAX = isqrt(7 * B // 12)
pmax = isqrt(B - 2)
psieve = bytearray(b'\1') * (pmax + 1)
psieve[:2] = b'\0\0'
psieve[4::2] = bytes((pmax - 4) // 2 + 1)
for p in range(3, isqrt(pmax) + 1, 2):
    if psieve[p]:
        psieve[p*p::2*p] = bytes((pmax-p*p)//(2*p)+1)
small = [p for p in range(3, isqrt(XMAX)+1, 2) if psieve[p]]

def root(n, p):
    """Tonelli–Shanks, with explicit verification of the result."""
    if p % 4 == 3:
        r = pow(n, (p+1)//4, p)
    else:
        t, e = p - 1, 0
        while t % 2 == 0:
            t //= 2
            e += 1
        z = 2
        while pow(z, (p-1)//2, p) == 1:
            z += 1
        r, m, b, c = pow(n, (t+1)//2, p), e, pow(n, t, p), pow(z, t, p)
        while b != 1:
            i, v = 0, b
            while v != 1:
                v = v*v % p
                i += 1
            assert 0 < i < m
            h = pow(c, 1 << (m-i-1), p)
            r, c, m = r*h % p, h*h % p, i
            b = b*c % p
    assert 2*r*r % p == 1
    return r

def sigma_square(x):
    s = 1
    for t in small:
        if t*t > x:
            break
        if x % t:
            continue
        e = 0
        while x % t == 0:
            x //= t
            e += 1
        s *= (t**(2*e+1)-1)//(t-1)
    return s if x == 1 else s*(x*x+x+1)

prime_heights = windows = square_residues = numerator_tests = tall = 0
for p in range(7, pmax+1, 2):
    if p % 8 not in (1, 7) or not psieve[p]:
        continue
    q = p*p
    while q <= B-2:
        prime_heights += 1
        g = (p*q-1)//(p-1)
        klo = 3 if q == isqrt(q)**2 else 2
        lo = isqrt((L-1)//q)+1
        hi = min(XMAX, isqrt(max(0, (g-p*klo)//2)))
        if lo <= hi:
            windows += 1
            a = root((p+1)//2, p)
            for r in (a, p-a):
                x0 = lo + (r-lo) % p
                if x0 % 2 == 0:
                    x0 += p
                for x in range(x0, hi+1, 2*p):
                    square_residues += 1
                    A = x*x
                    k, remainder = divmod(g-2*A, p)
                    assert not remainder and A*q >= L
                    if not klo <= k <= B-q:
                        continue
                    if A > q-k:
                        continue
                    s = sigma_square(x)
                    numerator_tests += 1
                    if p*s != 2*A*(p-1)+1:
                        continue
                    assert (q-s) == (p-1)*k and q+k <= B
                    print("HIT", x, p, q, k)
                    tall += 1
        q *= p
print(f'{prime_heights=} {windows=} {square_residues=} {numerator_tests=} {tall=}')
assert tall == 0

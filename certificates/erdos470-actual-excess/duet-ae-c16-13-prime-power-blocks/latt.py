"""Enumerate {i in [0,N): (A i + B) mod m in [lo, hi]} via a Gauss-reduced 2D lattice (output-sensitive)."""
def gauss(u, v):
    def dot(a, b): return a[0]*b[0] + a[1]*b[1]
    if dot(u, u) > dot(v, v): u, v = v, u
    while True:
        uu = dot(u, u)
        q = (2*dot(u, v) + uu)//(2*uu)      # round(dot/uu)
        v = (v[0] - q*u[0], v[1] - q*u[1])
        if dot(v, v) >= uu: return u, v
        u, v = v, u
def fdiv(a, b): return a//b
def cdiv(a, b): return -((-a)//b)
def interval(c0, c1, lo, hi):
    """integers t with lo <= c0 + c1 t <= hi."""
    if c1 == 0: return (0, -1) if not (lo <= c0 <= hi) else None
    if c1 > 0: return cdiv(lo - c0, c1), fdiv(hi - c0, c1)
    return cdiv(hi - c0, c1), fdiv(lo - c0, c1)
def enum(N, m, A, B, lo, hi):
    """yield (i, r) with 0 <= i < N, r = (A i + B) mod m in [lo, hi]."""
    if N <= 0: return
    W = max(1, (hi - lo + 1)//N)
    b1, b2 = gauss((W, A % m), (0, m))
    det = b1[0]*b2[1] - b1[1]*b2[0]
    X1 = W*(N - 1)            # x = W i in [0, X1]; y in [lo, hi]; base point (0, B)
    # c = (b1x*(y-B) - b1y*(x-0))/det over the box corners
    cs = [b1[0]*(y - B) - b1[1]*x for x in (0, X1) for y in (lo, hi)]
    if det < 0: cs = [-c for c in cs]; d = -det
    else: d = det
    cmin, cmax = cdiv(min(cs), d), fdiv(max(cs), d)
    for c in range(cmin, cmax + 1):
        x0 = c*b2[0]; y0 = B + c*b2[1]
        ix = interval(x0, b1[0], 0, X1); iy = interval(y0, b1[1], lo, hi)
        if ix is None: ix = (-10**80, 10**80)
        if iy is None: iy = (-10**80, 10**80)
        a0, a1 = max(ix[0], iy[0]), min(ix[1], iy[1])
        for a in range(a0, a1 + 1):
            x = x0 + a*b1[0]; y = y0 + a*b1[1]
            yield x//W, y
if __name__ == "__main__":
    import random, sys
    sys.path.insert(0, '.')
    from fs import list_in
    random.seed(7)
    for t in range(4000):
        m = random.randint(1, 10**random.randint(1, 12)); N = random.randint(0, 300)
        A = random.randint(0, 3*m); B = random.randint(0, m - 1)
        lo = random.randint(0, m - 1); hi = random.randint(lo, m - 1)
        got = sorted(i for i, r in enum(N, m, A, B, lo, hi))
        assert got == list_in(N, m, A, B, lo, hi), (N, m, A, B, lo, hi, got)
        for i, r in enum(N, m, A, B, lo, hi): assert r == (A*i + B) % m
    print("lattice enumerator agrees with the floor-sum bisection on 4000 random cases")

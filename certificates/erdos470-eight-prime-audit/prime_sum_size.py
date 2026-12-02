"""Size and excess bounds for the remaining three prime-sum cases, using only integers."""

M = 815_634_435
SIGMA_M = 2 * M - 6
X_MIN = M + 100_001
X_MAX = 864_422_822
Y_MAX = 917_238_237
E_MAX = 2_544_896_778


def prefix(x, y, z):
    n = M * x * y * z
    sigma = SIGMA_M * (x + 1) * (y + 1) * (z + 1)
    return n, sigma, 2 * n - sigma


def size_bounds(step):
    low = high = None
    cells = 0
    for xl in range(X_MIN, X_MAX + 1, step):
        xu = min(xl + step - 1, X_MAX)
        ylimit = min(Y_MAX, 2 * xu - M + 4, E_MAX - M + 5 - xl)
        for yl in range(xl + 2, ylimit + 1, step):
            yu = min(yl + step - 1, ylimit)
            zl, zu = xl + yl - 7, xu + yu + 7
            n0, c0, d0 = prefix(xl, yl, zl)
            n1, c1, d1 = prefix(xu, yu, zu)
            e_floor = M + xl + yl - 5
            t0 = e_floor + 1
            assert c0 > E_MAX and d0 * t0 > c0 and d1 > 0

            # By monotone abundancy, C/D at either corner bounds the actual C/D.
            # Both remaining primes exceed the excess. For H=tw,
            # t+w <= t0 + H/t0 because (t-t0)(w-t0) >= 0.
            h_upper = (c0 * t0 * (t0 + 1) - 1) // (d0 * t0 - c0)
            # D*H = C(t+w+1)-E > 2*C*sqrt(H), since C>E.
            h_lower = max(t0 * (t0 + 2), (4 * c1 * c1) // (d1 * d1) + 1)
            if h_lower > h_upper:
                continue
            lower, upper = n0 * h_lower, n1 * h_upper
            if low is None or lower < low:
                low = lower
            if high is None or upper > high:
                high = upper
            cells += 1
    return cells, low, high


if __name__ == "__main__":
    minimum = M + 2 * X_MIN - 3
    e_low = next(e for e in range(minimum, minimum + 36) if e % 36 in (6, 30))
    print("excess interval", e_low, E_MAX)
    for step in (1_000_000, 200_000):
        cells, lower, upper = size_bounds(step)
        print("cell width", step, "retained", cells, "size interval", lower, upper)

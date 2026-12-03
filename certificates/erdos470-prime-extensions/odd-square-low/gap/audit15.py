"""Independent breadth-first support check with integer prime-power/seed comparisons."""

from bisect import bisect_right
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent


def upper_index(t, u):
    # With both seed exponents free, use 7u/(4t). A free slot is (base, current power).
    def boxes(n, s, free):
        U = s
        D = n
        for p, v in free:
            U *= p
            D *= p - 1
        if U < 2 * D:
            return Fraction(U, D)
        assert U != 2 * D
        small = n
        sigma = s
        for p, v in free:
            small *= v
            sigma *= (p * v - 1) // (p - 1)
        if sigma > 2 * small:
            return Fraction(0)
        assert sigma < 2 * small
        p, v = min(free, key=lambda z: z[0] * z[1])
        rest = tuple(z for z in free if z != (p, v))
        return max(
            boxes(n * v, s * ((p * v - 1) // (p - 1)), rest),
            boxes(n, s, rest + ((p, v * p * p),)),
        )

    return boxes(t, u, ((3, 81), (7, 7**10)))


def solve(t, u, ps):
    x = 81
    while 7 * (3 * x - 1) * u <= 24 * x * t:
        x *= 9
    y = 7**10
    while (3 * x - 1) * (7 * y - 1) * u <= 24 * x * y * t + 180:
        coefficient = 3 * (7 * y - 1) * u - 24 * y * t
        if coefficient > 0:
            z, rem = divmod((7 * y - 1) * u + 180, coefficient)
            if not rem and z >= 81:
                power = z
                while power % 9 == 0:
                    power //= 9
                if power == 1:
                    (here / "ALERT-audit.json").write_text(
                        json.dumps(
                            dict(N=str(z * y * t), cofactor=ps, X=str(z), Y=str(y))
                        )
                        + "\n"
                    )
                    raise ArithmeticError("Verify the exact solution.")
        y *= 49


def run(path, limit, k):
    pool = []
    with path.open() as lines:
        for line in lines:
            p, flags = map(int, line.split())
            if p > limit:
                break
            if flags & 2 and (p > 15 or p == 13):
                pool.append(p)
    # Build each layer before treating the next. The only look-ahead allows the next prime
    # to occupy all the later slots, ignoring the required congruence classes.
    layer = [((), 1, 1, 0)]
    last = []
    maxcap = 0
    sizes = []
    for j in range(k):
        following = []
        left = k - j
        for ps, t, u, count in layer:
            h = upper_index(t, u)
            if h == 0:
                continue

            # Exact monotone cutoff from h*(1+1/q+1/q²)^left>2.
            def possible(p):
                return h.numerator * (
                    p * p + p + 1
                ) ** left > 2 * h.denominator * p ** (2 * left)

            if possible(limit + 1):
                raise ValueError("Enlarge the certified prime classification.")
            lo = 1
            hi = limit + 1
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if possible(mid):
                    lo = mid
                else:
                    hi = mid
            maxcap = max(maxcap, lo)
            for index in range(
                bisect_right(pool, ps[-1] if ps else 7), bisect_right(pool, lo)
            ):
                p = pool[index]
                special = count + int(p % 3 == 1)
                if special > 1 or special + left - 1 < 1:
                    continue
                z = t * p * p
                v = u * (p * p + p + 1)
                seq = ps + (p,)
                if left == 1:
                    if 7 * v > 8 * z:
                        last.append(seq)
                        solve(z, v, seq)
                elif 7 * v * (p * p + p + 1) ** (left - 1) > 8 * z * p ** (
                    2 * (left - 1)
                ):
                    following.append((seq, z, v, special))
        sizes.append(len(following) if left > 1 else len(last))
        layer = following
    digest = sha256()
    for ps in sorted(last):
        digest.update((" ".join(map(str, ps)) + "\n").encode())
    print(
        json.dumps(
            dict(
                k=k,
                stage_counts=sizes,
                terminal_supports=len(last),
                largest_cap=maxcap,
                sha256=digest.hexdigest(),
                solutions=0,
            )
        )
    )


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect candidate alerts and enable assertions.")
    run(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))

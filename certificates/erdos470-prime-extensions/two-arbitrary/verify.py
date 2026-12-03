"""Independent exponent boxes for small last primes and exact algebra for large ones."""

from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
previous = root.parent / "repeated-witness"
base = run_path(str(previous / "check_cores.py"))
boxes = run_path(str(root.parent / "repeated-terminal" / "independent.py"))["boxes"]
direct = base["direct"]
sieve = [i for i in range(3, 20001, 2) if base["prime"](i)]


def is_provably_composite(q):
    if q % 2 == 0:
        return q != 2
    # Each failed strong test is a certificate of compositeness. A survivor alerts.
    a = q - 1
    shift = 0
    while a % 2 == 0:
        a //= 2
        shift += 1
    for small in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if q == small:
            return False
        v = pow(small, a, q)
        if v in (1, q - 1):
            continue
        for _ in range(1, shift):
            v = v * v % q
            if v == q - 1:
                break
        else:
            return True
    return False


def all_last(m, s, p, goals, ct):
    D = p * s - 2 * (p - 1) * m
    assert D
    if D > 0:
        single_bound = multiple_bound = (s - 1) // D
    else:
        qcap = (2 * m * (p - 1) - 1) // (-D)
        if qcap <= p:
            return
        if qcap <= 256:
            ct["box_supports"] += 1
            for q in sieve[bisect_right(sieve, p) : bisect_right(sieve, qcap)]:
                for powers, e in boxes(m, s, ((p, 1), (q, 1)), goals):
                    yield p ** powers[p], q, q ** powers[q], e
            return
        # With final multiplicity one, (Dq+ps)z=s(q+1)+(p-1)E.
        qsingle = (p * s - 1) // (-D)
        single_bound = s * (qsingle + 1) + (p - 1) * max(goals)
        # With multiplicity at least two, split at z=2*s*q.
        multiple_bound = qcap * (2 * p * s * s + (s + 1) * (p - 1) * max(goals) + 2 * s)
    z = p
    while z <= max(single_bound, multiple_bound):
        H = m * z
        S = s * ((p * z - 1) // (p - 1))
        t = tuple(e for e in goals if e % gcd(2 * H, S) == 0)
        if t:
            if z <= single_bound:
                denom = s - D * z
                assert denom > 0
                ct["single_excess_tests"] += len(t)
                for e in t:
                    q, r = divmod(s * (p * z - 1) - (p - 1) * e, denom)
                    if not r and q > p:
                        yield z, q, q, e
            if z <= multiple_bound:
                ct["repeated_excess_tests"] += len(t)
                for q, b, e in direct(H, S, p, t):
                    yield z, q, q**b, e
        z *= p


def main():
    cores = json.loads((previous / "cores.json").read_text())
    assert (
        sha256(json.dumps(cores, separators=(",", ":")).encode()).hexdigest()
        == "904e641b3326bbb1cc8205e630f39b54ea23dd133d1f93e0e72be92ddffd2162"
    )
    ct = Counter()
    for a, b, fs, goals in cores:
        m = 3**a * 7**b * prod(fs)
        s = (
            sum(3**i for i in range(a + 1))
            * sum(7**i for i in range(b + 1))
            * prod(p + 1 for p in fs)
        )
        assert fs[-1] > max(goals)
        assert 4 * m <= 20000 * (2 * m - s)
        for p in sieve[
            bisect_right(sieve, fs[-1]) : bisect_right(sieve, 4 * m // (2 * m - s))
        ]:
            if s * (p + 1) >= 2 * m * p or s * p * p <= 2 * m * (p - 1) ** 2:
                continue
            es = tuple(e for e in goals if e % gcd(2 * m * p, s) == 0)
            if not es:
                continue
            ct["first_prime_choices"] += 1
            for z, q, Q, e in all_last(m, s, p, es, ct):
                assert 2 * m * z * Q + e == s * ((p * z - 1) // (p - 1)) * (
                    (q * Q - 1) // (q - 1)
                )
                if is_provably_composite(q):
                    ct["composites"] += 1
                    continue
                out = dict(
                    a=a,
                    b=b,
                    fs=fs,
                    p=str(p),
                    z=str(z),
                    q=str(q),
                    Q=str(Q),
                    e=e,
                    n=str(m * z * Q),
                )
                (root / "ALERT-independent.json").write_text(json.dumps(out) + "\n")
                raise ArithmeticError(
                    "Check the candidate and establish primality independently."
                )
    print("cores", len(cores), "counts", dict(ct), "candidates", 0)


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-independent.json").exists():
        raise SystemExit("Read any candidate and enable assertions.")
    assert not is_provably_composite(127) and is_provably_composite(341)
    assert (7, 2, 36) in direct(45, 78, 5, (36,))
    for m, s, p, c, q, b, e in (
        (27, 40, 5, 1, 7, 1, 30),
        (27, 40, 5, 2, 11, 1, 30),
        (189, 320, 11, 1, 13, 2, 18),
        (27, 40, 5, 2, 11, 2, 1570),
    ):
        assert (p**c, q, q**b, e) in all_last(m, s, p, (e,), Counter())
    main()

"""Light exact shards at the start of each arm for the trap seed, a=3, cut c=ceil(5A/(2d)).
Filters: physical output/primality residues and the exact equation projected mod 8, 9, 25, 49, 13, 11 (all necessary)."""
import sys, time
from math import prod
from gmpy2 import mpz, is_prime
import p13reduce as R
from p13arms import Eq, physical
E = Eq(R.A, R.B, 157, (5, 2))
assert E.y == R.y3 and E.rlo == R.r_lo
MODS = (8, 9, 25, 49, 13, 11)
def classes(arm):
    per = prod(MODS); allowed = []
    sets = {m: set(R.proj[m][arm]) for m in MODS}
    return per, [x for x in range(per) if all(x % m in sets[m] for m in MODS)]
def run(arm, budget):
    per, res = classes(arm)
    lo = int(E.rlo) if arm == 0 else int(E.y); hi = int(E.c) - 1 if arm == 0 else int(E.u)
    base = lo - lo % per; t0 = time.time(); tested = 0; hits = []; covered_to = lo - 1
    while time.time() - t0 < budget:
        for x in res:
            v = base + x
            if v < lo or v > hi: continue
            tested += 1
            if arm == 0:
                t = E.r_arm(mpz(v))
                if t is not None: hits.append((t, v))
            else:
                r = E.t_arm(mpz(v))
                if r is not None: hits.append((v, r))
        covered_to = min(hi, base + per - 1); base += per
        if covered_to >= hi: break
    secs = time.time() - t0
    return dict(arm='r' if arm == 0 else 't', lo=lo, covered_to=covered_to, ints=covered_to - lo + 1, slots_tested=tested,
                secs=round(secs, 1), us_per_slot=round(1e6*secs/max(tested, 1), 2), period=per, classes=len(res), hits=hits)
if __name__ == '__main__':
    budget = float(sys.argv[1])
    print(f"trap a=3: y={E.y} r_lo={E.rlo} c={E.c} u={E.u}")
    for arm in (0, 1):
        out = run(arm, budget); print(out, flush=True)
        for t, r in out['hits']:
            print("  INTEGER HIT", t, r, "physical:", physical(t, r), "full:", E.full(t, r))

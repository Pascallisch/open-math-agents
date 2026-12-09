import sys, time
import sympy as sp
from itertools import product
from dd_general import analyse, P, dl, OFFS
SHIFTS = [(2, 0), (2, 1), (10**3, 100), (10**15, 21600)]
part, nparts = int(sys.argv[1]), int(sys.argv[2]); HMAX = int(sys.argv[3])
cases = [(off, hh) for off in OFFS for hh in product(range(1, HMAX+1), repeat=3) if max(hh) == HMAX]
cases = cases[part::nparts]
fails = 0; t0 = time.time()
for off, hts in cases:
    try:
        r = analyse(off, hts)
    except AssertionError as ex:
        print("%-12s %s DEGENERATE: top x-coefficient rho of r1 vanishes identically (method needs the next-order variant)" % (off, hts)); sys.stdout.flush()
        degen = globals().setdefault('degen', []); degen.append((off, hts)); continue
    q = r["det"].as_expr(); ok = None
    for P0, D0 in SHIFTS:
        cs = sp.Poly(sp.expand(q.subs({P: P+P0, dl: dl+D0})), P, dl).coeffs()
        if all(c < 0 for c in cs) or all(c > 0 for c in cs):
            ok = (P0, D0, "<0" if cs[0] < 0 else ">0"); break
    rho_ok = not (r["rho_root"].is_integer and r["rho_root"] >= 12)
    fails += (ok is None) or not rho_ok
    print("%-12s %s m=%3d n=%d rho=%s root %s; det(P,delta) degree %d sign-certificate %s" %
          (off, hts, r["m"], r["n"], sp.factor(r["rho"]), r["rho_root"], r["deg"], ok)); sys.stdout.flush()
print("part %d/%d: cases %d, failures %d, degenerate %d, time %.0f s" % (part, nparts, len(cases), fails, len(globals().get("degen", [])), time.time() - t0))

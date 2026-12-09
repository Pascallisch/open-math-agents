import sys, time
import sympy as sp
from itertools import product
from dd_general import analyse, P, dl, OFFS
SHIFTS = [(2, 0), (2, 1), (10**3, 100), (10**15, 21600)]
hts_list = [hh for hh in product((1, 2, 3), repeat=3)]
if len(sys.argv) > 1: hts_list = [hh for hh in product(range(1, int(sys.argv[1]) + 1), repeat=3)]
fails = 0; t0 = time.time()
for off in OFFS:
    for hts in hts_list:
        r = analyse(off, hts)
        q = r["det"].as_expr(); ok = None
        for P0, D0 in SHIFTS:
            cs = sp.Poly(sp.expand(q.subs({P: P+P0, dl: dl+D0})), P, dl).coeffs()
            if all(c < 0 for c in cs) or all(c > 0 for c in cs):
                ok = (P0, D0, "<0" if cs[0] < 0 else ">0"); break
        rho_ok = not (r["rho_root"].is_integer and r["rho_root"] >= 12)
        fails += (ok is None) or not rho_ok
        print("%-12s %s m=%3d n=%d rho=%s root %s; det(P,delta) degree %d sign-certificate %s" %
              (off, hts, r["m"], r["n"], sp.factor(r["rho"]), r["rho_root"], r["deg"], ok))
        sys.stdout.flush()
print("cases %d, failures %d, time %.0f s" % (len(OFFS)*len(hts_list), fails, time.time() - t0))

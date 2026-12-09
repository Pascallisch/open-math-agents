import sys, time
from itertools import product
from dd_general import OFFS
from dd_general2 import analyse2
part, nparts, HMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
cases = [(off, hh) for off in OFFS for hh in product(range(1, HMAX+1), repeat=3) if max(hh) == HMAX][part::nparts]
fails = nxt = 0; t0 = time.time()
for off, hts in cases:
    r = analyse2(off, hts)
    bad = r["ok"] is None or r["bad"]
    fails += bool(bad); nxt += r["kind"] == "next-order"
    print("%-12s %s m=%3d n=%2d %-10s %s; det degree %d sign-certificate %s%s" % (off, hts, r["m"], r["n"], r["kind"], r["note"],
          r["deg"], r["ok"], "  FAIL bad j %s" % r["bad"] if bad else "")); sys.stdout.flush()
print("part %d/%d HMAX %d: cases %d, failures %d, next-order %d, time %.0f s" % (part, nparts, HMAX, len(cases), fails, nxt, time.time()-t0))

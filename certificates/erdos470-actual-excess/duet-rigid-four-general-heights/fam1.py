import sys, time
from dd_general2 import analyse2
fam = sys.argv[1]; lo, hi = int(sys.argv[2]), int(sys.argv[3])
for a in range(lo, hi+1):
    off, hts = ((2, 4, 8), (1, a, 1)) if fam == "E1" else ((-2, 2, 4), (1, 1, a))
    t0 = time.time(); r = analyse2(off, hts)
    print(off, hts, "m=%d n=%d %s %s det degree %d sign-certificate %s bad %s (%.0f s)" % (r["m"], r["n"], r["kind"], r["note"], r["deg"], r["ok"], r["bad"], time.time()-t0)); sys.stdout.flush()

import sys
from itertools import product
from exc_pos import check
from dd_general import OFFS
H = int(sys.argv[1]); part, nparts = int(sys.argv[2]), int(sys.argv[3])
cases = [(o, hh) for o in OFFS for hh in product(range(1, H+1), repeat=3) if len(sys.argv) < 5 or max(hh) == H]
for i, (o, hh) in enumerate(cases):
    if i % nparts != part: continue
    for row in check(o, hh):
        print(o, hh, "j=%s root %s quad %s pos roots %s kernel %s Lin limit %s irrational %s" % row, flush=True)

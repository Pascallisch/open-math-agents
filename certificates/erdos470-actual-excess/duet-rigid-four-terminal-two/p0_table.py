"""Summarize p0_sweep_*.out into the DR-C1-P0-508 table (exact P0* per class). usage: p0_table.py [outfile]"""
import re, glob, sys, math
from itertools import product
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
want = ['C %s %s' % (','.join(map(str, o)), ''.join(map(str, hh))) for o in OFFS for hh in product(range(1, 8), repeat=3) if max(hh) == 7]
rows = {}
for fn in sorted(glob.glob('p0_sweep_[0-9]*.out')):
    for l in open(fn):
        if not l.startswith('C '): continue
        k = l.split(' | ')[0]
        m = re.search(r'P0\* = (\d+(?:/\d+)?) \(= ceil (\d+)\) ; attained at piece i = (\d+) \(w <= ([0-9/]+)\) by (\w+)', l)
        dk = re.search(r'delta_K = ([0-9/]+)', l); tm = re.search(r'\| (\d+)s$', l.strip())
        rows[k] = (m.group(1), int(m.group(2)), int(m.group(3)), m.group(5), dk.group(1), int(tm.group(1))) if m and dk and 'PASS-BAND' in l else ('FAIL', None, None, None, None, None)
miss = [k for k in want if k not in rows]; fails = [k for k, r in rows.items() if r[0] == 'FAIL']
out = open(sys.argv[1], 'w') if len(sys.argv) > 1 else sys.stdout
print("# DR-C1-P0-508 table: class | P0* exact | ceil | log10 | piece | term | delta_K | seconds", file=out)
for k in want:
    if k in rows and rows[k][0] != 'FAIL':
        r = rows[k]; print("%s | %s | %d | %.4f | %d | %s | %s | %d" % (k, r[0], r[1], math.log10(r[1]), r[2], r[3], r[4], r[5]), file=out)
    else: print("%s | %s" % (k, 'MISSING' if k not in rows else 'FAIL'), file=out)
ok = [(r[1], k) for k, r in rows.items() if r[0] != 'FAIL']
vals = sorted(set(v for v, _ in ok))
print("# classes %d/508 done, %d missing, %d FAIL" % (len(ok), len(miss), len(fails)), file=out)
if ok:
    mn, mx = min(ok)[0], max(ok)[0]
    print("# min P0* = %d (log10 %.4f) at %s" % (mn, math.log10(mn), ', '.join(k[2:] for v, k in ok if v == mn)), file=out)
    print("# max P0* = %d (log10 %.4f) at %s" % (mx, math.log10(mx), ', '.join(k[2:] for v, k in ok if v == mx)), file=out)
    print("# distinct values: %s" % ', '.join('%d (%d classes)' % (v, sum(1 for w, _ in ok if w == v)) for v in vals), file=out)
    print("# attaining piece/term: %s" % sorted(set((r[2], r[3]) for r in rows.values() if r[0] != 'FAIL')), file=out)
    print("# delta_K values: %s ; total seconds %d" % (sorted(set(r[4] for r in rows.values() if r[0] != 'FAIL')), sum(r[5] for r in rows.values() if r[0] != 'FAIL')), file=out)

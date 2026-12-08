"""Summarize the chain-mode runs (seeds 301-304, 50,000 chains each): totals, physical hits, passing outputs."""
import re, glob, sys
tot = {}; rows = []
for f in sorted(sys.argv[1:]):
    L = open(f).read().splitlines()
    st = eval(L[0].split('stats: ')[1])
    for k, v in st.items(): tot[k] = tot.get(k, 0) + v
    for l in L:
        if 'physical True' in l:
            m = re.search(r'rank\s+(\d+)\s+J ([\d.e+]+).*D ([\d.e+]+)\s+z0 (\d+)\s+p (\d+).*passing \[([^\]]*)\].*PB (\w+)\s+LemmaV (\w+)', l)
            r, J, D, z0, p, pas, pb, lv = m.groups()
            rows.append((l.split()[0], int(r), float(J), float(D), int(p), [int(x) for x in pas.split(',') if x.strip()], pb, lv))
print("totals over runs:", tot)
rows = list({(r[2], r[3], r[4]): r for r in rows}.values())   # dedupe repeats of the same (M, G) across seeds
wp = [r for r in rows if r[5]]
print("distinct physical wrong targets (R372 side conditions, p prime > 942):", len(rows), "; with >= 1 passing output:", len(wp),
      "; max passing outputs:", max(len(r[5]) for r in rows))
print("(PB) failures:", sum(r[6] == 'False' for r in rows), "; Lemma V failures:", sum(r[7] == 'False' for r in rows))
print("smallest J: physical %.3e, with a passing output %.3e" % (min(r[2] for r in rows), min(r[2] for r in wp)))
print("physical hits with a passing output (tag, rank of M, J, D_M, p, passing outputs):")
for r in sorted(wp, key=lambda r: (-len(r[5]), r[2])): print("  %-16s %2d  J %.3e  D %.3e  p %d  %s" % (r[0], r[1], r[2], r[3], r[4], r[5]))

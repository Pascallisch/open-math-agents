import re, glob, collections
rows = {}
files = ["run_all_h4.out"] + glob.glob("run_h5b_*.out") + glob.glob("run_h6_*.out") + glob.glob("run_h7_*.out") + glob.glob("run_h8_*.out")
pat = re.compile(r"^\((-?\d+), (-?\d+), (-?\d+)\)\s+\((\d+), (\d+), (\d+)\) m=\s*(\d+) n=\s*(\d+)\s+(?:(main|next-order)\s+)?(.*?);")
for f in files:
    for line in open(f):
        mm = pat.match(line)
        if not mm: continue
        g = mm.groups(); off = tuple(map(int, g[0:3])); hts = tuple(map(int, g[3:6]))
        kind = g[8] or "main"; rest = g[9]
        rho = rest.split("rho=")[1].split(" root")[0] if "rho=" in rest else "NEXT"
        rows[(off, hts)] = (int(g[6]), kind, rho)
print("rows", len(rows))
for K in (3, 4, 5, 6):
    cls = collections.defaultdict(set)
    for (off, hts), (m, kind, rho) in rows.items():
        cls[(off, tuple(min(a, K) for a in hts))].add((m, rho))
    bad = {k: v for k, v in cls.items() if len(v) > 1}
    print("K", K, "classes", len(cls), "inconsistent", len(bad), list(bad.items())[:2])

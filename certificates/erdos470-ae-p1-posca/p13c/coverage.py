"""AE-P13 trap a=3: check every shard's done file against shards.txt and the union with the light-run slices.
Arms: r-arm r in [r_lo, c-1] (any t >= y); t-arm t in [y, u] with r >= c. Light run (weak filters, superset of strong):
r in [691748969624274, 691802610899399]; t in [345874484812139, 346343068070999] with r >= 864686212030345,
which is vacuous there because r(t) >= r(346343068070999) = 511291122643746906 (monotone)."""
import re, p13reduce as R
from p13arms import Eq
E = Eq(R.A, R.B, 157, (43, 20)); rlo, c, y, u = int(E.rlo), int(E.c), int(E.y), int(E.u)
assert (rlo, c, y, u) == (691748969624274, 743630142346097, 345874484812139, 4957534282307065)
light = {'r': [(691748969624274, 691802610899399, 96457836)], 't': [(345874484812139, 346343068070999, 451396746)]}
ivs = {'r': [], 't': []}; tot = {'r': [0, 0], 't': [0, 0]}; hits = 0; bad = 0
for line in open('sweep/shards.txt'):
    sid, arm, lo, hi = line.split(); lo, hi = int(lo), int(hi)
    s = open(f'sweep/done/{sid}.done').read()
    m = re.search(r'^SHARD arm=(\w) lo=(\d+) hi=(\d+) crt_candidates=(\d+) slots=(\d+) hits=(\d+)', s, re.M)
    if not m or (m.group(1), int(m.group(2)), int(m.group(3))) != (arm, lo, hi): print('BAD', sid); bad += 1; continue
    h = int(m.group(6)) + len(re.findall(r'^HIT', s, re.M)); hits += h
    tot[arm][0] += int(m.group(4)); tot[arm][1] += int(m.group(5)); ivs[arm].append((lo, hi))
for arm, (a, b) in (('r', (rlo, c-1)), ('t', (y, u))):
    allv = sorted([(lo, hi) for lo, hi, _ in light[arm]] + ivs[arm])
    gaps = [(allv[i][1], allv[i+1][0]) for i in range(len(allv)-1) if allv[i][1] + 1 != allv[i+1][0]]
    ok = allv[0][0] == a and allv[-1][1] == b and not gaps
    print(f"{arm}-arm target [{a},{b}] = {b-a+1} integers; light slice {light[arm][0][:2]} ({light[arm][0][2]} weak slots, 0 hits); "
          f"{len(ivs[arm])} shards [{ivs[arm][0][0]},{ivs[arm][-1][1]}]: CRT candidates {tot[arm][0]}, strong slots tested {tot[arm][1]}; "
          f"union exact, contiguous, disjoint: {ok} gaps/overlaps {gaps}")
    bad += not ok
print(f"shards checked {sum(len(v) for v in ivs.values())}/40, bad {bad}, hits {hits}")
print("AE-P13 trap a=3 CLOSED" if bad == 0 and hits == 0 else "NOT CLOSED")

# AE-C5 ledger comparison (separate from the independent arithmetic): Duet's main-lane units/*.out against Posca's
# two-repeat/units_two.txt.gz (commit f3f8f48).
import gzip, re, ast, glob
P = {}; PO = 0
for l in gzip.open('units_two.txt.gz', 'rt'):
    m = re.match(r'UNIT_DONE (\d+),(\d+) secs=\S+ stats=(\{.*\}) hits=(\d+)', l)
    if m: P[(int(m[1]), int(m[2]))] = (ast.literal_eval(m[3]), int(m[4]))
    elif l.startswith('OPEN5'): PO += 1
D = {}
for f in glob.glob('units/*.out'):
    for l in open(f):
        m = re.match(r'UNIT (\d+),(\d+) secs=\S+ (\{.*\})', l)
        if m: D[(int(m[1]), int(m[2]))] = ast.literal_eval(m[3])
print('units: Duet %d Posca %d same set %s; Posca OPEN5 lines %d' % (len(D), len(P), set(D) == set(P), PO))
eqo = sum(D[u]['open5'] == P[u][0]['OPEN5'] for u in D)
le = sum(D[u]['p6'] <= P[u][0]['prefixes'] for u in D)
diff = sum(P[u][0]['prefixes'] - D[u]['p6'] for u in D)
print('open five-prefix nodes agree on %d/%d units (Duet %d, Posca %d)' % (eqo, len(D), sum(D[u]['open5'] for u in D), sum(P[u][0]['OPEN5'] for u in P)))
print('Duet bounded six-prefixes <= Posca prefixes on %d/%d units; Posca prefixes - Duet bounded = %d (Posca: 83,517 from open nodes)' % (le, len(D), diff))
print('Duet: six-prefixes %d, X %d, Xskip %d; Posca: prefixes %d, X %d, Xskip %d' % (
    sum(D[u]['p6'] for u in D), sum(D[u]['X'] for u in D), sum(D[u]['Xskip'] for u in D),
    sum(P[u][0]['prefixes'] for u in P), sum(P[u][0]['X'] for u in P), sum(P[u][0]['Xskip'] for u in P)))
print('hits: Duet', 0, 'Posca', sum(P[u][1] for u in P))

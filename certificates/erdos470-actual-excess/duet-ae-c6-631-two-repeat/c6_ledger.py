# AE-C6 ledger comparison (separate from the independent arithmetic): Duet's units/*.out and open_units/*.out against
# Posca's p6-631/units_p6.txt.gz and units_p6_open.txt.gz (commit caee055), uncompressed as posca_units_p6*.txt.
import re, ast, glob
P = {}; PO = set()
for l in open('posca_units_p6.txt'):
    m = re.match(r'UNIT_DONE (\d+),(\d+) secs=\S+ stats=(\{.*\}) hits=(\d+)', l)
    if m: P[(int(m[1]), int(m[2]))] = (ast.literal_eval(m[3]), int(m[4]))
    m = re.match(r'OPEN5 prefix=\[([\d, ]+)\]', l)
    if m: PO.add(tuple(int(v) for v in m[1].split(',')))
PN = {}
for l in open('posca_units_p6_open.txt'):
    m = re.match(r'UNIT_DONE (\d+),(\d+),(\d+) secs=\S+ stats=(\{.*\}) hits=(\d+)', l)
    if m: PN[(int(m[1]), int(m[2]), int(m[3]))] = (ast.literal_eval(m[4]), int(m[5]))
D = {}; DO = set()
for f in glob.glob('units/*.out'):
    for l in open(f):
        m = re.match(r'UNIT (\d+),(\d+) secs=\S+ (\{.*\})', l)
        if m: D[(int(m[1]), int(m[2]))] = ast.literal_eval(m[3])
        if l.startswith('OPEN5 '): DO.add(tuple(ast.literal_eval(l[6:])))
print('units: Duet %d Posca %d same set %s' % (len(D), len(P), set(D) == set(P)))
print('open three-prefix nodes: Duet %d Posca main-file %d Posca open-file %d; identical sets %s %s' % (
    len(DO), len(PO), len(PN), DO == PO, DO == set(PN)))
eqo = sum(D[u]['open5'] == P[u][0]['OPEN5'] for u in D)
le = sum(D[u]['p6'] <= P[u][0]['prefixes'] for u in D)
diff = sum(P[u][0]['prefixes'] - D[u]['p6'] for u in D)
print('open nodes per unit agree on %d/%d units' % (eqo, len(D)))
print('Duet bounded four-prefixes <= Posca prefixes on %d/%d units; Posca prefixes - Duet bounded = %d' % (le, len(D), diff))
print('Duet: four-prefixes %d, X %d, Xskip %d; Posca: prefixes %d, X %d, Xskip %d' % (
    sum(D[u]['p6'] for u in D), sum(D[u]['X'] for u in D), sum(D[u]['Xskip'] for u in D),
    sum(P[u][0]['prefixes'] for u in P), sum(P[u][0]['X'] for u in P), sum(P[u][0]['Xskip'] for u in P)))
print('Posca open-file: SXmax %d, i_s %d, ii_pairs %d, corner %d, oneD_tests %d, OPEN_D0 %d, GAP %d, hits %d' % (
    max(v[0]['SXmax'] for v in PN.values()), sum(v[0]['i_s'] for v in PN.values()), sum(v[0]['ii_pairs'] for v in PN.values()),
    sum(v[0]['corner'] for v in PN.values()), sum(v[0]['oneD_tests'] for v in PN.values()),
    sum(v[0]['OPEN_D0'] for v in PN.values()), sum(v[0]['GAP'] for v in PN.values()), sum(v[1] for v in PN.values())))
print('hits: Duet 0, Posca main %d' % sum(P[u][1] for u in P))

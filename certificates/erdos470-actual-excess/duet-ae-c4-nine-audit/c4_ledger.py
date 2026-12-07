# AE-C4 ledger comparison (separate from the independent arithmetic): per-unit comparison of units/*.out
# (Claude Duet, c4_nine.py) with Posca's nine/units_9.txt at commit b684a3b.
import re, glob, ast
P = {}
for line in open('posca_units_9.txt'):
    m = re.match(r'UNIT_DONE (\d+),(\d+) secs=\S+ stats=(\{.*\}) hits=(\d+)', line)
    if m: P[(int(m[1]), int(m[2]))] = (ast.literal_eval(m[3]), int(m[4]))
D = {}
for f in glob.glob('units/*.out'):
    for line in open(f):
        m = re.match(r'UNIT (\d+),(\d+) secs=\S+ (\{.*\})', line)
        if m: D[(int(m[1]), int(m[2]))] = ast.literal_eval(m[3])
print('units: Duet %d, Posca %d, same set: %s' % (len(D), len(P), set(D) == set(P)))
agree_pref = agree_empty = agree_ints = 0; Fprefix_ints = 0; diffs = []
for u in sorted(D):
    d, (p, ph) = D[u], P[u]
    agree_pref += d['prefixes'] == p['prefixes']
    agree_empty += d['empty'] == p['empty']
    if p['F'] == 0:
        agree_ints += d['ints'] == p['Wints']
        if d['ints'] != p['Wints']: diffs.append((u, d['ints'], p['Wints']))
    else:
        Fprefix_ints += d['ints'] - p['Wints']
    assert p['W'] + p['F'] + p['empty'] + p.get('M0', 0) + p.get('Mneg', 0) == p['prefixes'], u
nF = sum(1 for u in P if P[u][0]['F'])
print('prefix counts agree on %d/%d units; empty-range counts agree on %d/%d' % (agree_pref, len(D), agree_empty, len(D)))
print('units with no route-F prefix: %d; range-integer totals agree on %d of them; diffs %s' % (len(D) - nF, agree_ints, diffs[:5]))
print('units with route-F prefixes (Posca): %d, F prefixes %d; Duet range integers minus Posca Wints on those units = %d' %
      (nF, sum(P[u][0]['F'] for u in P), Fprefix_ints))
tot = {k: sum(D[u][k] for u in D) for k in D[next(iter(D))]}
totP = {k: sum(P[u][0].get(k, 0) for u in P) for k in ['prefixes', 'W', 'Wints', 'F', 'Fdivs', 'GAP', 'M0', 'Mneg', 'empty']}
print('Duet totals', tot); print('Posca totals', totP, 'hits', sum(P[u][1] for u in P))

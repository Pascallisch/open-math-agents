# AE-C6 copy of aec5/c5_main.py (NS = 4).
# AE-C5 main lane (Claude Duet): every bounded six-prefix of c5_nodes.py, then c5_term.terminal.
# OPEN five-prefix nodes (A5 * (947/946)^2 >= B5) are only counted here; they are closed separately.
import sys, os, time
import c6_nodes as n
import c6_term as t
def run_unit(unit):
    t0 = time.time()
    s1, s2 = unit
    A = n.c.A0 * (s1 + 1) * (s2 + 1); B = n.c.B0 * s1 * s2
    st = dict(p6=0, open5=0, X=0, Xskip=0, eq=0, a_steps=0, GAP=0, pairs=0, R0=0, amax=0)
    hits = []; r0 = []; opens = []
    def rec(A, B, path, k):
        if k == n.NS - 1 and A * n.U2n >= B * n.U2d:
            st['open5'] += 1; opens.append(tuple(path)); return
        if k == n.NS:
            st['p6'] += 1
            h = []; t.terminal(A, B, set(path), st, h, r0)
            for x in h: hits.append((tuple(path),) + x)
            return
        for s in n.kids(A, B, path[-1], n.NS - k):
            rec(A * (s + 1), B * s, path + [s], k + 1)
    rec(A, B, [s1, s2], 2)
    return unit, st, hits, r0, opens, time.time() - t0
if __name__ == '__main__':
    from multiprocessing import Pool
    U = n.units()
    os.makedirs('units', exist_ok=True)
    done = {tuple(int(v) for v in f[:-4].split('_')) for f in os.listdir('units') if f.endswith('.out')}
    todo = [u for u in U if u not in done]
    print('units %d done %d todo %d' % (len(U), len(done), len(todo)), flush=True)
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as p:
        for unit, st, hits, r0, opens, sec in p.imap_unordered(run_unit, todo):
            fn = 'units/%d_%d.out' % unit
            with open(fn + '.tmp', 'w') as fh:
                fh.write('UNIT %d,%d secs=%.1f %s\n' % (unit + (sec, st)))
                for h in hits: fh.write('HIT %s\n' % (h,))
                for r in r0: fh.write('R0 %s\n' % (r,))
                for o in opens: fh.write('OPEN5 %s\n' % (list(o),))
            os.replace(fn + '.tmp', fn)
            print('UNIT %d,%d secs=%.1f %s hits=%d' % (unit + (sec, st, len(hits))), flush=True)

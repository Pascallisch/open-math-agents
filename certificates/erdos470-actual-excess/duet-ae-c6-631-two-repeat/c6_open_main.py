# AE-C6 copy of aec5/c5_open_main.py (NS = 4).
# AE-C5: close every open five-prefix node (c5_open.open_node), unit by unit, with per-unit result files.
import sys, os, time
from gmpy2 import mpz
import c6_nodes as n, c6_open as o
def run_unit(unit):
    t0 = time.time(); s1, s2 = unit
    st = o.new_st(); hits = []; low = []; nodes = [0]
    def rec(A, B, path, k):
        if k == n.NS - 1:
            if A * n.U2n >= B * n.U2d:
                nodes[0] += 1; o.open_node(A, B, path, st, hits, low)
            return
        for s in n.kids(A, B, path[-1], n.NS - k): rec(A * (s + 1), B * s, path + [s], k + 1)
    rec(n.c.A0 * (s1 + 1) * (s2 + 1), n.c.B0 * s1 * s2, [s1, s2], 2)
    st['nodes'] = nodes[0]
    return unit, st, hits, low, time.time() - t0
if __name__ == '__main__':
    from multiprocessing import Pool
    U = n.units(); os.makedirs('open_units', exist_ok=True)
    done = {tuple(int(v) for v in f[:-4].split('_')) for f in os.listdir('open_units') if f.endswith('.out')}
    todo = [u for u in U if u not in done]
    print('units %d done %d todo %d' % (len(U), len(done), len(todo)), flush=True)
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as p:
        for unit, st, hits, low, sec in p.imap_unordered(run_unit, todo):
            fn = 'open_units/%d_%d.out' % unit
            with open(fn + '.tmp', 'w') as fh:
                fh.write('OUNIT %d,%d secs=%.1f %s\n' % (unit + (sec, st)))
                for h in hits: fh.write('HIT_HIGH %s\n' % (h,))
                for l in low: fh.write('HIT_LOW %s\n' % (l,))
            os.replace(fn + '.tmp', fn)
            print('OUNIT %d,%d secs=%.1f nodes=%d hits=%d low=%d' % (unit + (sec, st['nodes'], len(hits), len(low))), flush=True)

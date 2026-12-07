"""Detached AE-P1 driver: full exact k-tree of ae_search.py, split into (h1, h2) units, 4 workers, resumable.
Each finished unit writes one 'UNIT_DONE' line (stats, hits) to OUT; HIT/GAP/ZERO_RESULTANT lines are written
immediately.   python3 ae_driver.py k OUT"""
import sys, os, time
from multiprocessing import Pool
import ae_search as S
k, OUT = int(sys.argv[1]), sys.argv[2]
def work(u):
    st = {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}; hits = []; lines = []
    t = time.time()
    S.search(k, 104, 105, 157, 0, 0, st, hits, lines.append, fixed=list(u))
    for hp in hits:
        Q, Sg, lhs, rhs, ok = S.verify([(317, 4)] + [(x, 1) for x in hp])
        lines.append(f"VERIFIED_HIT Q=317^4*{'*'.join(map(str, hp))} Q={Q} sigma={Sg} 104sigma={lhs} 105Q+157={rhs} equal={ok}")
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    us = S.units(k)
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            if l.startswith('UNIT_DONE'):
                a = l.split()[1].split(','); done.add((int(a[0]), int(a[1])))
    todo = [u for u in us if u not in done]
    print(f"k={k} units={len(us)} done={len(done)} todo={len(todo)}", flush=True)
    with Pool(4) as pool, open(OUT, 'a') as f:
        for u, st, hits, lines, secs in pool.imap_unordered(work, todo):
            for l in lines: f.write(l + "\n")
            f.write(f"UNIT_DONE {u[0]},{u[1]} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
            if hits: print("HIT in unit", u, flush=True)
    print("ALL DONE", flush=True)

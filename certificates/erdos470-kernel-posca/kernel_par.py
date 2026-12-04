"""Parallel driver for kernel_search.search: split the tree at depth D, W workers, one log line per finished branch.

  python3 -u kernel_par.py k W D OUTDIR [A B C PMIN] [--only p1,p2,...]
Branch enumeration uses exactly the same window and deficiency tests as kernel_search.rec, so the
union of DONE branches equals the full tree iff every listed branch is DONE.
"""
import sys, os, time
from math import prod
from multiprocessing import Pool
from sympy import nextprime
import kernel_search as ks

def branches(k, A, B, PMIN, D):
    out = []
    def rec(ps, m, S, r, depth):
        if depth == D:
            out.append(tuple(ps)); return
        p = nextprime(ps[-1] if ps else PMIN)
        while True:
            w = [p]
            for _ in range(r - 1): w.append(nextprime(w[-1]))
            if A * S * prod(x + 1 for x in w) <= B * m * prod(w): break
            if A * S * (p + 1) < B * m * p:
                rec(ps + [p], m * p, S * (p + 1), r - 1, depth + 1)
            p = nextprime(p)
    rec([], 1, 1, k, 0)
    return out

def work(args):
    k, A, B, C, PMIN, br = args
    t = time.time()
    sols, st = ks.search(k, A, B, C, PMIN, start=br)
    return br, sols, st, time.time() - t

if __name__ == '__main__':
    k, W, D, outdir = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rest = [a for a in sys.argv[5:] if not a.startswith('--')]
    A, B, C, PMIN = (int(x) for x in rest) if rest else (104, 105, 105, 630)
    only = [a for a in sys.argv[5:] if a.startswith('--only=')]
    os.makedirs(outdir, exist_ok=True)
    brs = branches(k, A, B, PMIN, D)
    if only:
        pre = tuple(int(x) for x in only[0][7:].split(','))
        brs = [b for b in brs if b[:len(pre)] == pre]
    log = open(os.path.join(outdir, 'log.txt'), 'a')
    print(f"START k={k} A={A} B={B} C={C} PMIN={PMIN} D={D} branches={len(brs)} W={W}", file=log, flush=True)
    tot = {'prefixes': 0, 'pen': 0}; allsols = []
    with Pool(W) as pool:
        for br, sols, st, dt in pool.imap_unordered(work, [(k, A, B, C, PMIN, b) for b in brs]):
            for s in sols:
                print("SOLUTION", s, file=log, flush=True)
            allsols += sols
            tot['prefixes'] += st['prefixes']; tot['pen'] += st['pen']
            print(f"DONE {br} prefixes={st['prefixes']} pen={st['pen']} sols={len(sols)} sec={dt:.1f}", file=log, flush=True)
    print(f"END k={k} C={C} branches={len(brs)} two-left_prefixes={tot['prefixes']} penultimate_primes={tot['pen']} solutions={len(allsols)} {allsols}", file=log, flush=True)

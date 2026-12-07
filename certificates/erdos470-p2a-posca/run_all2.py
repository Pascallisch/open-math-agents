"""Resumable P2-A census driver, window solver (p2a_window.solve_y), E in {6,18}, P0=524287, p <= PCAP.
Skips every y already present (line 'Y <y> ...') in any of the DONE files; appends to OUT. 4 workers.
  python3 run_all2.py YLIST OUT PCAP DONEFILE [DONEFILE ...]"""
import sys, os
from multiprocessing import Pool
from p2a_window import solve_y
YL, OUT, PCAP = sys.argv[1], sys.argv[2], int(sys.argv[3]); DONEF = sys.argv[4:] + [OUT]
def work(y):
    st, out = solve_y(y, [6, 18], 524287, pcap=PCAP)
    return y, st, out
if __name__ == '__main__':
    ys = [int(l) for l in open(YL) if l.strip()]
    done = set()
    for fn in DONEF:
        if os.path.exists(fn):
            for l in open(fn):
                if l.startswith('Y '): done.add(int(l.split()[1]))
    todo = [y for y in ys if y not in done]
    print(f"total {len(ys)} done {len(done)} todo {len(todo)}", flush=True)
    with Pool(4) as pool, open(OUT, 'a') as f:
        for y, st, out in pool.imap_unordered(work, todo, chunksize=2):
            for o in out: f.write(f"SOLUTION y={y} p={o[0]}^{o[1]} q={o[2]}^{o[3]} E_target={o[4]} sigma(N)-2N={o[5]} N={o[6]} sigma={o[7]}\n")
            f.write(f"Y {y} {st} solutions={len(out)} method=window\n"); f.flush()
    print("ALL DONE", flush=True)

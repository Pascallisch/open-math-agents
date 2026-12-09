"""Uniform root localisation and combined constants (h1_root.py) for the 508 classes. Resumable. usage: h1_sweep.py part nparts"""
import sys, os, subprocess, time, glob
from itertools import product
part, nparts = int(sys.argv[1]), int(sys.argv[2])
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
out = 'h1_sweep_%d.out' % part
done = set()
for fn in glob.glob('h1_sweep_[0-9]*.out'):
    done |= {ln.split(' | ')[0] for ln in open(fn) if ln.startswith('C ')}
cases = [(o, hh) for o in OFFS for hh in product(range(1, 8), repeat=3) if max(hh) == 7]
for i, (o, hh) in enumerate(cases):
    if i % nparts != part: continue
    key = 'C %s %s' % (','.join(map(str, o)), ''.join(map(str, hh)))
    if key in done: continue
    T0 = time.time()
    r = subprocess.run(['timeout', '7200', 'python3', 'h1_root.py', ','.join(map(str, o)), ''.join(map(str, hh))], capture_output=True, text=True)
    keep = [l.split(' [')[0] for l in r.stdout.splitlines() if l.startswith(('k2 =', 'M0/M1', 'combined', 'PASS', 'FAIL'))]
    res = ' ; '.join(keep) if keep and keep[-1].startswith(('PASS', 'FAIL')) else 'ERROR ' + r.stderr[-200:].replace('\n', ' ')
    with open(out, 'a') as f: f.write('%s | %s | %.0fs\n' % (key, res, time.time() - T0))
with open(out, 'a') as f: f.write('DONE\n')

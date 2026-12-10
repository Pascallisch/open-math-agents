"""P0*(class) for the 508 classes (DR-C1-P0-508): band_narrow.py with K = 13 pieces, as in sweeps/band_sample.out.
Resumable. usage: p0_sweep.py part nparts [sample]   ('sample' runs only the eight checkpoint classes of band_sample.sh)
Per-class full log: p0_logs/<offsets>_<caps>.log ; summary line per class in p0_sweep_<part>.out"""
import sys, os, subprocess, time, glob
from itertools import product
part, nparts = int(sys.argv[1]), int(sys.argv[2]); sample = len(sys.argv) > 3 and sys.argv[3] == 'sample'
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
SAMPLE = [((2, 4, 8), '117'), ((2, 4, 8), '777'), ((-2, 2, 4), '717'), ((-2, 2, 4), '171'), ((-2, 2, 8), '177'),
          ((-2, 2, 8), '773'), ((-2, 4, 8), '777'), ((-2, 4, 8), '527')]
out = 'p0_sweep_%d.out' % part
done = set()
for fn in glob.glob('p0_sweep_[0-9]*.out'):
    done |= {ln.split(' | ')[0] for ln in open(fn) if ln.startswith('C ')}
cases = SAMPLE if sample else [(o, ''.join(map(str, hh))) for o in OFFS for hh in product(range(1, 8), repeat=3) if max(hh) == 7]
for i, (o, hs) in enumerate(cases):
    if i % nparts != part: continue
    os_ = ','.join(map(str, o)); key = 'C %s %s' % (os_, hs)
    if key in done: continue
    T0 = time.time()
    r = subprocess.run(['timeout', '7200', 'python3', 'band_narrow.py', os_, hs, '13'], capture_output=True, text=True)
    open('p0_logs/%s_%s.log' % (os_, hs), 'w').write(r.stdout + ('\nSTDERR ' + r.stderr if r.stderr else ''))
    keep = [l for l in r.stdout.splitlines() if l.startswith(('EXACT', 'RESULT', 'piece'))]
    ex = [l for l in keep if l.startswith('EXACT')]; rs = [l for l in keep if l.startswith('RESULT')]
    res = (ex[0] + ' ; ' + rs[0]) if ex and rs else 'FAIL ' + ' '.join(k for k in keep if 'FAIL' in k)[-300:] + r.stderr[-200:].replace('\n', ' ')
    with open(out, 'a') as f: f.write('%s | %s | %.0fs\n' % (key, res, time.time() - T0))
with open(out, 'a') as f: f.write('DONE%s\n' % (' sample' if sample else ''))

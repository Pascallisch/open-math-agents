"""Joint-regime Z bound on the cap-7 model (jr_model.py) for the 508 classes. Resumable. usage: jr_msweep.py part nparts"""
import sys, os, subprocess, time, glob
from itertools import product
part, nparts = int(sys.argv[1]), int(sys.argv[2])
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
out = 'jr_msweep_%d.out' % part
done = set()
for fn in glob.glob('jr_msweep_[0-9]*.out'):
    done |= {ln.split(' | ')[0] for ln in open(fn) if ln.startswith('C ')}
cases = [(o, hh) for o in OFFS for hh in product(range(1, 8), repeat=3) if max(hh) == 7]
for i, (o, hh) in enumerate(cases):
    if i % nparts != part: continue
    key = 'C %s %s' % (','.join(map(str, o)), ''.join(map(str, hh)))
    if key in done: continue
    T0 = time.time()
    r = subprocess.run(['timeout', '7200', 'python3', 'jr_model.py', ','.join(map(str, o)), ''.join(map(str, hh))], capture_output=True, text=True)
    keep = [l.split(' [')[0] for l in r.stdout.splitlines() if l.startswith(('C1', 'C2', 'C3', 'C5', 'identity', 'PASS', 'FAIL'))]
    res = ' ; '.join(keep) if keep and keep[-1].startswith(('PASS', 'FAIL')) else 'ERROR ' + r.stderr[-200:].replace('\n', ' ')
    with open(out, 'a') as f: f.write('%s | %s | %.0fs\n' % (key, res, time.time() - T0))
with open(out, 'a') as f: f.write('DONE\n')

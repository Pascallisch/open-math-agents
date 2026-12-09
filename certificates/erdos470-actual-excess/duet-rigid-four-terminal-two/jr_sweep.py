"""Joint-regime Z bound (jr_bound.py) over every vector with heights <= 6, all four offset triples. Resumable."""
import sys, os, subprocess, time
from itertools import product
from dd_general import OFFS
part, nparts = int(sys.argv[1]), int(sys.argv[2])
out = 'jr_sweep_%d.out' % part
done = set()
if os.path.exists(out):
    done = {ln.split(' | ')[0] for ln in open(out) if ln.startswith('V ')}
cases = [(o, hh) for H in range(1, 7) for o in OFFS for hh in product(range(1, H+1), repeat=3) if max(hh) == H]
for i, (o, hh) in enumerate(cases):
    if i % nparts != part: continue
    key = 'V %s %s' % (','.join(map(str, o)), ''.join(map(str, hh)))
    if key in done: continue
    T0 = time.time()
    z = subprocess.run(['timeout', '3600', 'python3', 'jr_bound.py', ','.join(map(str, o)), ''.join(map(str, hh))], capture_output=True, text=True)
    keep = [l.split(' [')[0] for l in z.stdout.splitlines() if l.startswith(('C1', 'C2', 'C3', 'C5', 'identity', 'PASS', 'FAIL'))]
    res = ' ; '.join(keep) if keep and keep[-1].startswith(('PASS', 'FAIL')) else 'ERROR ' + z.stderr[-200:].replace('\n', ' ')
    with open(out, 'a') as f: f.write('%s | %s | %.0fs\n' % (key, res, time.time() - T0))
with open(out, 'a') as f: f.write('DONE\n')

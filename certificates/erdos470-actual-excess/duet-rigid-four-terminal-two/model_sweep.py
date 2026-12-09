"""Finite remainder, part 2: the 508 classes with caps in 1..7 and some cap 7 (each stands for all vectors with
a_i = cap_i where cap_i < 7 and a_i >= 7 where cap_i = 7).  Per class: certificate (model_cert.py), and on the
model 18 x^7 G_7: positive ratio (drive_pos.analyse + exc_pos.check), zero-ratio checks 1-2 (zero_all.py, SKIP3),
branch-local R (b23fast.py + b23j.py).  Resumable.  usage: model_sweep.py part nparts"""
import sys, os, subprocess, time
from itertools import product
part, nparts = int(sys.argv[1]), int(sys.argv[2])
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
out = 'msweep_%d.out' % part
done = set()
if os.path.exists(out):
    for ln in open(out):
        if ln.startswith('C '): done.add(ln.split(' | ')[0])
cases = [(o, hh) for o in OFFS for hh in product(range(1, 8), repeat=3) if max(hh) == 7]
os.makedirs('mcache', exist_ok=True)
def run(args, tmo, env=None):
    # per-step cache so a machine restart resumes inside a class; a step is cached only when it finished
    fn = os.path.join('mcache', '_'.join(a.replace(',', 'c').replace('.py', '') for a in args) + ('_S3' if env else '') + '.txt')
    if os.path.exists(fn): return open(fn).read()
    r = subprocess.run(['timeout', str(tmo), 'python3'] + args, capture_output=True, text=True, env=env)
    if r.returncode == 0:
        with open(fn + '.tmp', 'w') as f: f.write(r.stdout)
        os.replace(fn + '.tmp', fn)
    return r.stdout
for i, (o, hh) in enumerate(cases):
    if i % nparts != part: continue
    os_ = ','.join(map(str, o)); hs = ''.join(map(str, hh))
    key = 'C %s %s' % (os_, hs)
    if key in done: continue
    T0 = time.time()
    c = run(['model_cert_fast.py', os_, hs], 7200)
    cert = ' '.join(l for l in c.splitlines() if 'depth' in l or 'CERT' in l).replace('(need >= 5)', '').replace('(need > 0)', '').replace('(need >= 4)', '') or 'cert ERROR'
    p = run(['model_run.py', '7', 'pos_one.py', os_, hs], 3600)
    pos = (p.strip().splitlines() or ['pos ERROR'])[-1]
    z = run(['model_run.py', '7', 'zero_all.py', os_, hs], 7200, dict(os.environ, SKIP3='1'))
    zr = ' '.join(l.split(' [')[0] for l in z.splitlines() if l.startswith(('PASS', 'FAIL'))) or 'zero ERROR'
    b1 = run(['model_run.py', '7', 'b23fast.py', os_, hs, '30'], 3600)
    w0 = ' '.join(l.split(' [')[0] for l in b1.splitlines() if l.startswith('c^3')) or 'b23fast ERROR'
    b2 = run(['model_run.py', '7', 'b23j.py', os_, hs, '30', '12'], 3600)
    bl = [l for l in b2.splitlines() if l.startswith(('FOUND', 'no nullspace'))]
    rho = [l.split('rho1 = ')[1] for l in b2.splitlines() if 'rho1 =' in l][:1]
    br = (bl[0][:110] if bl else 'b23j ERROR') + (' rho1=' + rho[0] if rho else '')
    with open(out, 'a') as f:
        f.write('%s | %s | %s | %s | %s | %s | %.0fs\n' % (key, cert, pos, zr, w0, br, time.time() - T0))
with open(out, 'a') as f: f.write('DONE\n')

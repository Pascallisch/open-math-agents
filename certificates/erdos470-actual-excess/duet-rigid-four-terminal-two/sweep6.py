"""Finite remainder, part 1: every vector with heights <= 6 and largest height 5 or 6 (608 vectors).
Per vector: positive ratio (drive_pos.analyse + exc_pos.check), zero ratio checks 1-2 (zero_all.py, SKIP3: checks 3-4
are uniform), branch-local R (b23fast.py + b23j.py).  Resumable.  usage: sweep6.py part nparts"""
import sys, os, subprocess, time
from itertools import product
from dd_general import OFFS
part, nparts = int(sys.argv[1]), int(sys.argv[2])
out = 'sweep6_%d.out' % part
done = set()
if os.path.exists(out):
    for ln in open(out):
        if ln.startswith('V '): done.add(ln.split(' | ')[0])
cases = [(o, hh) for H in (5, 6) for o in OFFS for hh in product(range(1, H+1), repeat=3) if max(hh) == H]
for i, (o, hh) in enumerate(cases):
    if i % nparts != part: continue
    key = 'V %s %s' % (','.join(map(str, o)), ''.join(map(str, hh)))
    if key in done: continue
    T0 = time.time()
    try:
        from drive_pos import analyse
        from exc_pos import check
        R = analyse(o, hh)
        pos = 'pos gcd=%s common=%s bad=%s red=%d' % (R['gcd'], R['common'], R['bad'], len(R['red']))
        ex = check(o, hh)
        pos += ' exc=%s' % [(t_[0], t_[-1]) for t_ in ex]
    except Exception as e_:
        pos = 'pos ERROR %r' % e_
    os_ = ','.join(map(str, o)); hs = ''.join(map(str, hh))
    env = dict(os.environ, SKIP3='1')
    z = subprocess.run(['timeout', '5400', 'python3', 'zero_all.py', os_, hs], capture_output=True, text=True, env=env)
    zr = ' '.join(l.split(' [')[0] for l in z.stdout.splitlines() if l.startswith(('PASS', 'FAIL'))) or ('zero ERROR ' + z.stderr[-200:].replace('\n', ' '))
    b1 = subprocess.run(['timeout', '1800', 'python3', 'b23fast.py', os_, hs, '30'], capture_output=True, text=True)
    w0 = ' '.join(l.split(' [')[0] for l in b1.stdout.splitlines() if l.startswith('c^3')) or 'b23fast ERROR'
    b2 = subprocess.run(['timeout', '2400', 'python3', 'b23j.py', os_, hs, '30', '12'], capture_output=True, text=True)
    bl = [l for l in b2.stdout.splitlines() if l.startswith(('FOUND', 'no nullspace', 'R ='))]
    rho = [l.split('rho1 = ')[1] for l in b2.stdout.splitlines() if 'rho1 =' in l][:1]
    br = (bl[0][:120] if bl else 'b23j ERROR') + (' rho1=' + rho[0] if rho else '')
    with open(out, 'a') as f:
        f.write('%s | %s | %s | %s | %s | %.0fs\n' % (key, pos, zr, w0, br, time.time() - T0))
with open(out, 'a') as f: f.write('DONE\n')

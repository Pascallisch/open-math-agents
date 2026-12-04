"""Close all 367 UNTESTED intervals of c6_k6 with close_interval.py (unchanged), 4 workers.
Intervals wider than CHUNK are split into consecutive subranges [lo,hi] covering them exactly.
Each task: python -c 'sieve.extend(10**5); runpy close_interval.py' (sieve only speeds primerange)."""
import re, subprocess, sys, os
from multiprocessing import Pool
PY = '/workspace/erdos470-grok-scratch/venv/bin/python'
CHUNK = 250_000_000
tasks = []
for l in open('untested_full.txt'):
    m = re.search(r'prefix=\((.*)\) penultimate_prime_in=\[(\d+),(\d+)\]', l)
    if not m: continue
    pre = m[1].replace(' ', ''); lo, hi = int(m[2]), int(m[3])
    a = lo
    while a <= hi:
        b = min(hi, a + CHUNK - 1); tasks.append((pre, a, b)); a = b + 1
import os
done=set()
if os.path.exists('closed/all_tasks.txt'):
    for l in open('closed/all_tasks.txt'):
        m=re.search(r'rc=0 .*prefix=\[(.*)\] penultimate in \[(\d+),(\d+)\] primes_tested',l)
        if m: done.add((m[1].replace(' ',''),int(m[2]),int(m[3])))
print('already closed', len(done))
tasks=[t for t in tasks if t not in done]
tasks.sort(key=lambda t: -(t[2] - t[1]))
CODE = "import sys,runpy; from sympy import sieve; sieve.extend(10**5); sys.argv=['close_interval.py']+sys.argv[1:]; runpy.run_path('close_interval.py', run_name='__main__')"
def run(t):
    pre, a, b = t
    r = subprocess.run([PY, '-c', CODE, '6', '6', pre, str(a), str(b)], capture_output=True, text=True)
    return t, r.returncode, r.stdout.strip(), r.stderr.strip()[-500:]
if __name__ == '__main__':
    print('tasks', len(tasks), flush=True)
    with Pool(4) as p, open('closed/all_tasks.txt', 'a') as f:
        for t, rc, out, err in p.imap_unordered(run, tasks):
            f.write(f"rc={rc} {out} {err}\n".replace('\n\n', '\n')); f.flush()
    print('DONE', flush=True)

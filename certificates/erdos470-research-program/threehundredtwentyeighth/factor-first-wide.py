"""Certify the next widest first-crossing states after the previously closed thirty."""
from concurrent.futures import ThreadPoolExecutor
from heapq import heappush,heapreplace
from pathlib import Path
from factor_early_top import go
import fcntl,json
lock=Path('factor-first-wide.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
N=256
old={(a['p'],a['q'],a['r']) for a in json.loads(Path('early-crt-top-factor-3e32.json').read_text()) if a['status']=='exact' and not a['candidates']}
assert len(old)==30
heap=[]
with Path('early-crt-surviving-3e32.ndjson').open() as src:
    for i,l in enumerate(src,1):
        if not l.startswith('{"lane":"first"'):continue
        a=json.loads(l)
        t=tuple(a[key] for key in ('p','q','r'))
        k=int(a['fine'])
        if t in old or k<=262144:continue
        h=(k,i,a)
        if len(heap)<N:heappush(heap,h)
        elif k>heap[0][0]:heapreplace(heap,h)
heap.sort(reverse=True)
assert len(heap)==N
Path('first-wide-next-256-targets.json').write_text(json.dumps(heap,indent=2)+'\n')
with Path('first-wide-next-256-certs.ndjson').open('x',buffering=1) as dst,ThreadPoolExecutor(max_workers=3) as pool:
    exact=0
    for a in pool.map(go,heap):
        dst.write(json.dumps(a,separators=(',',':'))+'\n')
        if a.get('candidates'):
            Path('ALERT-b1-first-wide').write_text(json.dumps(a,indent=2)+'\n')
            raise SystemExit('Exact ordered pair needs independent inspection')
        exact+=a['status']=='exact'
print('next first-wide states',N,'complete factorizations',exact,'open',N-exact)

"""Start/resume exact factor certificates for one finite early-crossing lane."""
import json
import sys
import fcntl
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from factor_early_top import go

lane=sys.argv[1]
assert lane=='second'
lock=Path('factor-second.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
src=Path('early-crt-surviving-3e32.ndjson')
dst=Path('early-second-factors-3e32.ndjson')
known=set()
if dst.exists():
    for line in dst.read_text().splitlines():
        a=json.loads(line)
        k=(a['p'],a['q'],a['r'])
        assert k not in known
        known.add(k)
jobs=[]
proofcount=0
with src.open() as f:
    for i,line in enumerate(f,1):
        a=json.loads(line)
        if a['lane']!=lane:continue
        proofcount+=1
        if (a['p'],a['q'],a['r']) not in known:
            jobs.append((int(a['fine']),i,a))
assert proofcount==3264 and len(jobs)+len(known)==proofcount
with ThreadPoolExecutor(max_workers=4) as pool, dst.open('a',buffering=1) as out:
    for a in pool.map(go,jobs):
        out.write(json.dumps(a,separators=(',',':'))+'\n')
        if a.get('candidates'):
            Path('ALERT-b1-early-second').write_text(json.dumps(a,indent=2)+'\n')
            raise SystemExit('Exact integral pair needs immediate independent check')
counts={}
with dst.open() as f:
    for line in f:
        a=json.loads(line)
        key=a['status']
        counts[key]=counts.get(key,0)+1
    assert sum(counts.values())==proofcount
print('b1 early second certified factor outcomes',counts)

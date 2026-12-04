"""Resume disjoint exact cofactor ranges. Stop immediately on a hit."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from pathlib import Path
from hashlib import sha256
import fcntl,time
root=Path(__file__).resolve().parent
lock=(root/'search.lock').open('a+')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
source=sha256((root/'one_power.cpp').read_bytes()).hexdigest()
def shard(j):
    lo=j*50000000+1;hi=(j+1)*50000000
    path=root/f'cofactor-{j:02}.json'
    if path.exists():
        old=json.loads(path.read_text())
        assert old['source']==source and old['lo']==lo and old['hi']==hi
        return
    p=subprocess.Popen(['nice','-n','7',str(root/'one_power'),str(lo),str(hi)],stdout=subprocess.PIPE,text=True)
    for line in p.stdout:
        if line.startswith('HIT'):
            alert=root/f'ALERT-shard-{j:02}.txt'
            with alert.open('a') as f: f.write(line)
        else: result=line.strip()
    assert p.wait()==0 and result.startswith(f'range {lo} {hi} ')
    entry=dict(lo=lo,hi=hi,source=source,receipt=result,at=datetime.now(timezone.utc).isoformat())
    path.with_suffix('.tmp').write_text(json.dumps(entry)+'\n');path.with_suffix('.tmp').replace(path)
    if (root/f'ALERT-shard-{j:02}.txt').exists():raise RuntimeError('Review the hit')
with ThreadPoolExecutor(max_workers=2) as pool: list(pool.map(shard,range(20)))

"""Longer exact retry for the explicitly open wide states, without rerunning closed ones."""
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from subprocess import check_output
from math import prod
import fcntl,json
import factor_early_top as solve
lock=Path('retry-first-wide-four.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
def long_factor(n):
    words=list(map(int,check_output(['factor',str(n)],text=True,timeout=100).split(':',1)[1].split()))
    assert prod(words)==n
    return Counter(words)
solve.factor=long_factor
opened={(a['p'],a['q'],a['r']) for a in map(json.loads,Path('first-wide-next-256-certs.ndjson').read_text().splitlines()) if a['status']=='open'}
targets=[z for z in json.loads(Path('first-wide-next-256-targets.json').read_text()) if tuple(z[2][k] for k in ('p','q','r')) in opened]
assert len(targets)==len(opened)==4
with Path('first-wide-retry-four-certs.ndjson').open('x',buffering=1) as dst,ThreadPoolExecutor(2) as pool:
    for cert in pool.map(solve.go,targets):
        dst.write(json.dumps(cert,separators=(',',':'))+'\n')
        print(cert['r'],cert['status'],len(cert.get('candidates',[])),flush=True)
        if cert.get('candidates'):
            Path('ALERT-b1-first-wide-retry').write_text(json.dumps(cert,indent=2)+'\n')
            raise SystemExit('Exact pair needs independent verification')

"""Resume an independent director census of 1001 <= |k| <= 10000 at arbitrary excess."""
from pathlib import Path
from time import monotonic
import fcntl, json, runpy, sys

here=Path(__file__).resolve().parent
source=runpy.run_path(str(here/'primitive_inverse.py'))
alternate=runpy.run_path(str(here/'forced_scale.py'))
def run():
    log=here/'outer-director.jsonl'
    lock=(here/'outer-director.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    done=set()
    if log.exists():
        for line in log.read_text().splitlines():
            r=json.loads(line)
            done.add((r['b'],r['j']))
    for (b,j),all_points in sorted(source['source_slopes']('/tmp/e470-scout-mordell',10000).items()):
        points=[row for row in all_points if abs(row[0])>=1001]
        if not points or (b,j) in done:continue
        if b%2==0 or 3*j>=2*b:
            result=dict(status='parity or primitive abundance')
        else:
            result=alternate['census'](b,j,70000)
            if result['pending']:
                result['status']='residual'
            else:
                result['status']='examined'
        with log.open('a') as o:
            print(json.dumps(dict(result,b=b,j=j,points=points)),file=o)
if __name__=='__main__':run()

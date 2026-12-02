"""Resume the two remaining ten-prime cases, with one receipt per five-prime prefix."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cofactor
from accelerate import fast_two
from frontier import best

def next_choices(ps):
    h=prod(ps);s=prod(p+1 for p in ps);r=10-len(ps)
    assert 5*s<6*h
    for p in cofactor.bounded(h,s,ps[-1],r,5*s,6*h):
        if best(ps+(p,),10):yield ps+(p,)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('third',type=int,choices=(31,43))
    parser.add_argument('directory',type=Path)
    parser.add_argument('--fourth',type=int)
    parser.add_argument('--inventory',action='store_true')
    args=parser.parse_args()
    cofactor.two=fast_two
    taskdir=args.directory.resolve();taskdir.mkdir(parents=True,exist_ok=True)
    root=(13,19,args.third)
    rows=[]
    for ps in next_choices(root):
        if args.fourth and ps[-1]!=args.fourth:continue
        rows.extend(next_choices(ps))
    rows.sort(reverse=True)
    if args.inventory:
        for ps in rows:print(*ps)
        print('TOTAL',len(rows))
        return
    source=Path(__file__).resolve().parent
    signature=sha256(b''.join((source/name).read_bytes() for name in ('cofactor.py','accelerate.py','frontier.py','residual.py'))).hexdigest()
    for ps in rows:
        name='-'.join(map(str,ps));dst=taskdir/(name+'.json')
        if dst.exists():
            saved=json.loads(dst.read_text())
            if saved['source']==signature and saved['prefix']==list(ps) and saved['complete']:continue
            raise RuntimeError(f'unrecognized receipt {dst}')
        c=Counter()
        cofactor.free(ps,prod(ps),prod(p+1 for p in ps),5,c)
        if c['prime witnesses']:raise RuntimeError(f'verify witness at {ps}')
        out={'prefix':ps,'source':signature,'complete':True,'counts':c}
        tmp=dst.with_suffix('.tmp')
        tmp.write_text(json.dumps(out,sort_keys=True)+'\n');tmp.replace(dst)
        print('COMPLETE',*ps,dict(c),flush=True)
    print('FINAL',root,args.fourth,len(rows),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

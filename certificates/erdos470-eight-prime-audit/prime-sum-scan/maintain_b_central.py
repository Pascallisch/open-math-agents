"""Resume native finite B prime strips and preserve complete, checked receipts."""
import argparse
import fcntl
import hashlib
import json
import os
from math import isqrt
from pathlib import Path
import re
import subprocess
import tempfile
import time

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'b_fixed_modulus.cpp'
STATS=re.compile(r'range (\d+) (\d+) x (\d+) prime triples (\d+) projected (\d+) y\+1 hits (\d+) z\+1 hits (\d+)')
M=815634435

def exact_hits(lines):
    hits=[]
    for line in lines:
        if not line.startswith('survivor '):continue
        x,y,z,e,r=map(int,line.split()[1:]);v=M*x*y*z;a=(2*M-6)*(x+1)*(y+1)*(z+1);d=2*v-a
        s,rem=divmod(d*r+e,a)
        if rem:continue
        s-=1;disc=s*s-4*r
        if disc<0:continue
        h=isqrt(disc)
        if h*h!=disc or (s-h)%2:continue
        w,t=(s-h)//2,(s+h)//2
        if not e<w<t:continue
        if all(all(p%q for q in range(2,isqrt(p)+1)) for p in (w,t)):
            hits.append([x,y,z,w,t,e]);assert a*(w+1)*(t+1)-2*v*w*t==e
    return hits

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('directory',type=Path);ap.add_argument('--low',type=int,default=840000000)
    ap.add_argument('--high',type=int,default=864322822);ap.add_argument('--size',type=int,default=25000)
    ap.add_argument('--fast',action='store_true');ap.add_argument('--reverse',action='store_true')
    ap.add_argument('--thread',type=int,default=0);ap.add_argument('--threads',type=int,default=1)
    args=ap.parse_args();args.directory.mkdir(parents=True,exist_ok=True)
    source=HERE/('b_fixed_modulus_fast.cpp' if args.fast else 'b_fixed_modulus.cpp')
    digests={hashlib.sha256(path.read_bytes()).hexdigest() for path in (SOURCE,HERE/'b_fixed_modulus_fast.cpp')}
    source_digest=hashlib.sha256(source.read_bytes()).hexdigest()
    binary=Path(tempfile.gettempdir())/f'erdos470-outer-b-{source_digest[:16]}'
    # Coordinate independent shard workers and retries in this certificate directory.
    with (args.directory/'compile.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if not binary.exists():
            temporary=binary.with_name(binary.name+f'.{os.getpid()}.tmp')
            try:
                subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(source),'-lgmpxx','-lgmp','-o',str(temporary)],check=True)
                temporary.replace(binary)
            finally:
                temporary.unlink(missing_ok=True)
    work=list(enumerate(range(args.low,args.high+1,args.size)))
    if args.reverse:work.reverse()
    for index,lo in work:
        if index%args.threads!=args.thread:continue
        hi=min(args.high,lo+args.size-1);target=args.directory/f'{lo}-{hi}.json'
        with (args.directory/f'{lo}-{hi}.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            if target.exists():
                rec=json.loads(target.read_text());assert rec['lo']==lo and rec['hi']==hi and rec['source'] in digests
                if rec['solutions']:raise RuntimeError(f'candidate at {target}')
                continue
            clock=time.monotonic()
            result=subprocess.run([str(binary),str(lo),str(hi)],capture_output=True,text=True,check=True)
            lines=result.stdout.splitlines();match=STATS.fullmatch(lines[-1]);assert match
            low,high,roots,triples,projected,first,second=map(int,match.groups());assert (low,high)==(lo,hi)
            assert second==sum(line.startswith('survivor ') for line in lines)
            rec=dict(lo=lo,hi=hi,source=source_digest,roots=roots,triples=triples,projected=projected,
                     first=first,second=second,solutions=exact_hits(lines),elapsed_seconds=round(time.monotonic()-clock,2))
            tmp=target.with_suffix('.tmp');tmp.write_text(json.dumps(rec,separators=(',',':'))+'\n');tmp.replace(target)
            print(json.dumps(rec,separators=(',',':')),flush=True)
            if rec['solutions']:raise RuntimeError(f'candidate at {target}')

if __name__=='__main__':main()

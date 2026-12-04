"""Compute disjoint study groups; generate a stable digest of the exact coverage records."""
import hashlib
import subprocess
import sys
from escape_inputs import generate
from collections import Counter


def run(checker):
    groups=[(315,15),(1155,15),(1365,15),(315,60)]
    distinct={}
    for c,qw in groups:
        cases={}
        for n,e,ps in generate(c,qw,300):
            assert n not in cases and all(p<q for p,q in zip(ps,ps[1:]))
            cases[n]=(e,ps)
        for n,(e,ps) in cases.items():
            if n in distinct:
                assert distinct[n][:2]==(e,c)
            else:
                distinct[n]=e,c,ps
        print('source group',c,qw,len(cases),flush=True)
    inputs=''.join(f'{n} {e} {c} {len(ps)} '+' '.join(map(str,ps))+'\n' for n,(e,c,ps) in sorted(distinct.items()))
    proc=subprocess.run([checker],input=inputs,text=True,stdout=subprocess.PIPE,check=True)
    stats=Counter()
    max_fringe=0
    max_holes=0
    max_spans=0
    for n,line in zip(sorted(distinct),proc.stdout.splitlines(),strict=True):
        found,e,fringe,holes,spans=map(int,line.split())
        assert found==n and distinct[n][0]==e
        stats['classified']+=1
        stats['two holes']+=int(holes==2)
        stats['inside full central interval']+=int(fringe<=e)
        max_fringe=max(max_fringe,fringe)
        max_holes=max(max_holes,holes)
        max_spans=max(max_spans,spans)
    print(dict(stats),'largest fringe',max_fringe,'largest hole count',max_holes,'largest components',max_spans)
    print('input sha256',hashlib.sha256(inputs.encode()).hexdigest())
    print('classification sha256',hashlib.sha256(proc.stdout.encode()).hexdigest())


if __name__=='__main__':
    run(sys.argv[1])

"""Validate finite B scan receipts and print their disjoint inclusive intervals."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def summarize(root,low,high,require_complete):
    digests={sha256((HERE/name).read_bytes()).hexdigest()
             for name in ('b_fixed_modulus.cpp','b_fixed_modulus_fast.cpp')}
    rows=sorted((json.loads(f.read_text()) for f in root.glob('*.json')),key=lambda r:r['lo'])
    totals=Counter();intervals=[];records=sha256()
    for row in rows:
        assert row['lo']<=row['hi'] and low<=row['lo']<=row['hi']<=high
        assert row['source'] in digests and not row['solutions']
        assert row['triples']>=row['projected'] and row['first']>=row['second']
        assert all(row[key]>=0 for key in ('roots','triples','projected','first','second'))
        if intervals and intervals[-1][1]+1==row['lo']:
            intervals[-1][1]=row['hi']
        else:
            assert not intervals or intervals[-1][1]<row['lo']
            intervals.append([row['lo'],row['hi']])
        for k in ('roots','triples','projected','first','second'):totals[k]+=row[k]
        stable={k:row[k] for k in ('lo','hi','roots','triples','projected','first','second','solutions')}
        records.update(json.dumps(stable,separators=(',',':')).encode()+b'\n')
    missing=[];left=low
    for lo,hi in intervals:
        if left<lo:missing.append([left,lo-1])
        left=hi+1
    if left<=high:missing.append([left,high])
    print(json.dumps(dict(receipts=len(rows),covered=intervals,missing=missing,counts=dict(totals),
                          stable_sha256=records.hexdigest()),separators=(',',':')))
    if require_complete:assert not missing

if __name__=='__main__':
    ap=ArgumentParser(description=__doc__);ap.add_argument('directory',type=Path)
    ap.add_argument('--low',type=int,default=840000000);ap.add_argument('--high',type=int,default=864322822)
    ap.add_argument('--require-complete',action='store_true');args=ap.parse_args()
    summarize(args.directory,args.low,args.high,args.require_complete)

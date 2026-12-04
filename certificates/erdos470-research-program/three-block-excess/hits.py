"""Certify that all exact survivors in the seven receipts are semiperfect."""
import json
from pathlib import Path
from math import prod

def factor(n):
    pairs=[]
    d=2
    while d*d<=n:
        a=0
        while n%d==0:
            a+=1;n//=d
        if a:pairs.append((d,a))
        d+=1
    if n>1:pairs.append((n,1))
    return pairs

here=Path(__file__).resolve().parent
for e in (2,6,10,18,22,138,150):
    row=json.loads((here/f'e{e}.json').read_text())
    for n in row['exact_hits']:
        f=factor(n)
        assert prod((p**(a+1)-1)//(p-1) for p,a in f)==2*n+e
        ways={0:[]}
        for d in range(1,min(n,e+1)):
            if n%d:continue
            for k,v in list(ways.items()):
                if k+d<=e and k+d not in ways:ways[k+d]=v+[d]
        if e not in ways:
            (here/'ALERT.json').write_text(json.dumps(dict(n=n,factors=f,excess=e))+'\n')
            raise RuntimeError(('candidate',n))
        print(e,n,f,ways[e])

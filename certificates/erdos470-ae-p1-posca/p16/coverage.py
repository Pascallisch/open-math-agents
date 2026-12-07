import json
from cases import *
for n in CASES:
    c=case(n); rows=[json.loads(l) for l in open(f'{n}_intervals.jsonl')]
    prev=int(c['rmin'])-1; ok=True; hits=[]
    for r in rows:
        ok&= r['r_lo']==prev+1 and r['r_hi']>=r['r_lo']; prev=r['r_hi']; hits+=r['hits']
    ok&= prev==int(c['rmax'])
    print(n,'intervals',len(rows),'contiguous [rmin,rmax] exact:',ok,'r-values covered',prev-int(c['rmin'])+1,'hits',hits)

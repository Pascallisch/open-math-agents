# Compare stored POSCA-03 seeds A with 3A, 9A, ... when both are stored seeds (same data, no new census).
import json,sys
sys.path.insert(0,'.')
from bank import divisors
rows=json.load(open('diag_rows.json'))
byA={}
for r in rows: byA.setdefault(r['A'],[]).append(r)
for p in [3,9,27]:
    out=[]
    for A in byA:
        if p*A in byA:
            h1=max(x['H'] for x in byA[A]); h3=max(x['H'] for x in byA[p*A])
            e1=sorted({(x['r'],x['E']) for x in byA[A]}); e3=sorted({(x['r'],x['E']) for x in byA[p*A]})
            out.append((A,h1,h3,e1,e3))
    print('p',p,'pairs',len(out))
    for o in sorted(out,key=lambda o:-o[2])[:8]: print('  ',o)

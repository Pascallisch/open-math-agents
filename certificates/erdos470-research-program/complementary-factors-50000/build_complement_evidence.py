from pathlib import Path
from math import gcd,prod
import json
from complement_refine import factors,certificate
from complement_check import sigma
root=Path(__file__).resolve().parent
trees={row['input']['q']:row['tree'] for row in json.loads((root/'complement-14-trees.json').read_text())}
for q in (44075,49175):
    raw=json.loads((root/f'complement-{q}-large.json').read_text())
    trees[q]={'core':raw['core'],'reason':'subset','terms':raw['terms']}
result={}
for q in range(3,50001,2):
    fq=factors(q)
    if len(fq)<3:continue
    sig=sigma(fq);g=gcd(sig,2*(q+1));a=2*(q+1)//g;b=sig//g
    if b%2==0 or gcd(b,q)!=1:
        result[q]={'reason':'denominator'};continue
    if q in trees:
        result[q]=trees[q];continue
    core=b
    if a%2:core*=prod(p for p,e in factors(b).items() if e%2)
    if b*sigma(factors(core))>core*a:
        result[q]={'core':core,'reason':'abundancy'};continue
    terms=certificate(q,core,2000000)
    assert terms,(q,core)
    result[q]={'core':core,'reason':'subset','terms':terms}
(root/'complement-evidence.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
print('records',len(result))

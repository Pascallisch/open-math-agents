"""An unbounded-base, unbounded-exponent residue obstruction for a U-dominating block."""
from collections import Counter
from math import gcd
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def admissible(p,c):
    rows=[]
    w=1;s=1
    for e in range(660):
        k=c*(p-1)*pow(w,-1,48)%48
        for K in range(k or 48,55,48):
            if (K*s-c*p)%55 or (K*s-c*p)%3==0:continue
            if c==23 and gcd(K,55)>1:continue
            rows.append((K,e))
        w=w*p%48;s=(s*p+1)%165
    assert w==1 and s==1
    return rows

def main():
    gs=[]
    for c,X in [(23,[61,113,131]),(25,[67,73,107,137])]:
        bins=Counter();res=[];tot=0;extra={}
        for p in range(1,2640):
            if gcd(p,2640)>1:continue
            W=admissible(p,c);tot+=len(W)
            if W:res.append(p)
            bins[len(W)]+=1
            if p in X:
                extra[p]={k:[e for kk,e in W if kk==k] for k in sorted(set(kk for kk,e in W))}
        gs.append(dict(c=c,accepted_base_classes=res,total_base_classes=sum(bins.values()),count_residue_pairs=tot,exceptional=extra,histogram=bins))
        print(c,len(res),sum(bins.values()),tot,[(p,[(k,len(e)) for k,e in row.items()]) for p,row in extra.items()],flush=True)
    (root/'moving-dominant-wheel.json').write_text(json.dumps(gs,separators=(',',':'))+'\n')
if __name__=='__main__':main()

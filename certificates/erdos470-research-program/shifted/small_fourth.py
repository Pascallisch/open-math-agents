"""All small fourth shift primes against every projective quintic exponent class."""
from itertools import product
from math import isqrt,prod
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fourth_character import coordinate
from smooth_target import prep,F

V=[v for v in product(range(5),repeat=5) if next((t for t in v if t),0)==1]
def run(s,lam):
    Q=(2,3,s,19,lam)
    P,H,U,_=prep(Q)
    if U<=2:return dict(lam=lam,stage='index')
    if 5 not in H:return dict(lam=lam,stage='5_optional')
    rows=[(p,tuple(coordinate(q,p) for q in Q)) for p in P if p%5==1]
    must=[v for p,v in rows if p in H];opt=[(p,v) for p,v in rows if p not in H]
    L=tuple(coordinate(q,25) for q in Q)
    def pairing(v,w):return sum(a*b for a,b in zip(v,w))%5
    possible=[v for v in V if pairing(v,L) and all(not pairing(v,u) for u in must)]
    good=[]
    for v in possible:
        upper=U
        for p,w in opt:
            if pairing(w,v):
                upper*=F(p,p+1)
                if upper<=2:break
        if upper>2:good.append(v)
    return dict(lam=lam,stage='survives' if good else 'optional_characters',mandatory_survivors=len(possible),projective_survivors=good)

if __name__=='__main__':
    s,lo,hi=map(int,sys.argv[1:]);rows=[]
    for p in range(lo+(lo%2==0),hi+1,2):
        if p in (3,s,19) or any(p%j==0 for j in range(2,isqrt(p)+1)):continue
        rows.append(run(s,p))
    out=Path(__file__).with_name('small-fourth-'+'-'.join(sys.argv[1:])+'.json')
    out.write_text(json.dumps(rows))
    print(out.name,'surviving',[(z['lam'],len(z.get('projective_survivors',[]))) for z in rows if z['stage'] in ('survives','5_optional')],flush=True)

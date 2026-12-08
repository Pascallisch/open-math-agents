import json
from core2 import solve
from core1 import A_of
from gmpy2 import isqrt
out=[]
for b,frac in ((1,0.0000001),(1,0.3),(1,0.999),(4,0.5),(6,0.01)):
    A,s,D=A_of(b); K=2*A*s+6*D
    plo=s//D+1; phi=(s+isqrt(K))//D
    p1=int(plo+int((phi-plo)*frac)); p2=int(phi*3)
    r=solve(b,plant=(p1,p2))
    ok=any(z['p1']==p1 for z in r['solutions'])
    out.append(dict(b=b,planted_p1=p1,found=ok,n_intervals=r['n_intervals'])); print(out[-1],flush=True)
json.dump(out,open('plant.json','w'),indent=1)

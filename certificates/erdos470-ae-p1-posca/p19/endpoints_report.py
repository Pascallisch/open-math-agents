import json
from endpoints import *
from gmpy2 import is_prime
P=[967,1303,1423,1447,1627,631]
E=endpoints(P)
out=dict(seed_primes=P,G=str(E['G']),sigmaG=str(E['S']),A=str(E['A']),B=str(E['B']),umin=E['umin'],rfloor=E['rfloor'],rmax=E['rmax'],rows=[])
for r,l,h in E['rows']:
    sup=[u for u in (range(l,h+1) if h-l<100 else []) if u_ok(u,P,r)]
    if h-l>=100:
        first=next(u for u in range(l,h+1) if u_ok(u,P,r)); last=next(u for u in range(h,l-1,-1) if u_ok(u,P,r))
        sup=[first,'...',last]
    out['rows'].append(dict(r=r,r_supported_e=[e for e in range(1,13) if gcd(sum(r**j for j in range(e+1)),105*157)==1 and all(sum(r**j for j in range(e+1))%p for p in P+[317])],u_lo=l,u_hi=h,n_integers=h-l+1,supported_prime_u=sup))
    print(out['rows'][-1])
json.dump(out,open('endpoints.json','w'),indent=1)

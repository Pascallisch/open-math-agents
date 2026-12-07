"""Independently sum the exact expanded widths before applying the wheel."""
from pathlib import Path
from math import isqrt,gcd
from hashlib import sha256
import json
here=Path(__file__).resolve().parent
run=here/'q5813'
factors={r['r'] for r in json.loads((run/'erdos470-thing2-b1-second-prime-tail-factors.json').read_text())}
assert len(factors)==4500
t0,s0=3472773395,3472771968
low=2433619; high=7300853; H0=3*10**32
S=bytearray(b'\1')*(high+1);S[:2]=b'\0\0'
for p in range(2,isqrt(high)+1):
    if S[p]:S[p*p::p]=b'\0'*((high-p*p)//p+1)
count=width=factor_count=saved=widest=0
product_slots=hybrid_slots=hybrid_wins=0
h=sha256()
for r in range(low,high+1,2):
    if not S[r] or any((r+1)%p==0 for p in (5,7,13)):continue
    t=t0*r;s=s0*(r+1);d=t-s
    assert d>0
    if gcd(t,s)!=1:continue
    k=t*s+d
    u=max(r+1,s//d+1)|1
    v=(s+isqrt(k+d*d)-d)//d
    if v<u: continue
    def before_height(w):
        return 3*t*w*(s*(w+1)+1)>H0*(d*w-s)
    if not before_height(u):continue
    if not before_height(v):
        lo,hi=u,v
        while lo+1<hi:
            m=(lo+hi)//2
            if before_height(m):lo=m
            else:hi=m
        v=lo
    v-=1-v%2
    W=(v-u)//2+1
    count+=1;width+=W;widest=max(widest,W)
    if r in factors:
        factor_count+=1;saved+=W
    else:
        denv=d*v-s
        minZ=max(H0//(3*t)+1,(v*(s*(v+1)+1)+denv-1)//denv)
        maxZ=u*(s*(u+1)+1)//(d*u-s)
        modulus=4*s
        firstZ=minZ+(pow(t,-1,modulus)-minZ)%modulus
        C=max(0,(maxZ-firstZ)//modulus+1)
        product_slots+=C;hybrid_slots+=min(C,W)
        hybrid_wins+=(C<W)
    h.update(f'{r} {u} {v} {k}\n'.encode())
assert count==91807 and factor_count==4500
summary=dict(windows=count,raw=str(width),factored=factor_count,savedByFactors=str(saved),widest=widest,endpoints_digest=h.hexdigest(),product_slots=str(product_slots),best_raw_slots=str(hybrid_slots),product_prefers=hybrid_wins)
print(json.dumps(summary,sort_keys=True))
p=run/'lower-floor.out'
if p.is_file() and p.stat().st_size:
    out=json.loads(p.read_text())
    assert all(out[k]==summary[k] for k in ('windows','raw','factored','savedByFactors'))
    assert out['primePairs']==1 and out['p2Cap']==5807 and not out['exactHits']
    assert sum(out[k] for k in ('empty','factored','nonempty'))==count
    print('All independent width fields and exact receipt guards match')

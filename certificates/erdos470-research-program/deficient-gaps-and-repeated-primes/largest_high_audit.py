"""Swap input and output moduli in the large-terminal inversion."""
import json
from math import gcd,isqrt
from pathlib import Path
from sympy import isprime, primerange
H=146952546135759
S=(3**8-1)//2*((7**4-1)//6)*((13**5-1)//12)*((19**4-1)//18)
B=32000000
T=6500000000
R=3600000
P=251000000
assert T**3>S*(R+1)*(P+1)
for e,limit in [(3,T),(4,18000000)]:
    cnt=[0,0,0,0]
    def verify(z,q):
        if gcd(q,H*S)>1:return
        num=q**e
        v=(num*q-1)//(q-1)
        dr=z*v-q
        ds=z*num-q+1
        if dr%H or ds%(2*S):return
        prod=dr//H; total=2*ds//S-prod-1
        if not 0<prod<R*P or not 0<total<R+P:return
        cnt[3]+=1
        root=total**2-4*prod
        if root<=0 or isqrt(root)**2!=root:return
        x,y=total-isqrt(root),total+isqrt(root)
        if x%2 or y%2:return
        x//=2;y//=2
        if 1205257<x<y<q and isprime(x) and isprime(y) and isprime(q):
            data=[x,y,q,e];Path(__file__).with_name('ALERT-largest-audit.json').write_text(json.dumps(data))
            raise RuntimeError(data)
    for q in primerange(1205258,min(B,limit)+1):
        cnt[0]+=1
        v=sum(pow(q,i,H) for i in range(e+1))%H
        if gcd(v,H)!=1:continue
        z=q*pow(v,-1,H)%H
        if 0<z<=S//q**(e-2)+1:
            cnt[1]+=1;verify(z,q)
    if limit>B:
        ms=(625,4096,30941)
        cond=[{} for _ in ms]
        for m,table in zip(ms,cond):
            assert (2*S)%m==0
            for q in range(1,m):
                if gcd(q,m)==1:table.setdefault((q-1)*pow(q,-e,m)%m,[]).append(q)
        mod=625*4096*30941
        assert mod>limit
        units=[(mod//m)*pow(mod//m,-1,m) for m in ms]
        # For q>B, (r+1)(p+1)≤(R+1)q. Use a loose inclusive bound.
        zupper=S*(R+1)//(2*B**(e-1))+3
        for z in range(2,zupper+1,2):
            for a in cond[0].get(z%ms[0],[]):
                for b in cond[1].get(z%ms[1],[]):
                    ab=units[0]*a+units[1]*b
                    for c in cond[2].get(z%ms[2],[]):
                        q=(ab+units[2]*c)%mod
                        if B<q<limit:cnt[2]+=1;verify(z,q)
    print(e,'small primes, small residues, outer classes, reconstructed possible sums',*cnt,'zero witnesses',flush=True)

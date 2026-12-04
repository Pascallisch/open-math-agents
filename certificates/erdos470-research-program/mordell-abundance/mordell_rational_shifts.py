"""All rational multipliers and 1≤E≤1000 from each signed primary Mordell file."""
from math import gcd,prod
from functools import lru_cache
from pathlib import Path
from fractions import Fraction
from collections import Counter
from hashlib import sha256
import argparse,re,json
from mordell_multiplier_ratio import factors

def geom(p,e):return (p**(e+1)-1)//(p-1)
def omission(n,e):
    sums={0:()}
    for d in range(1,min(n,e+1)):
        if n%d:continue
        for s,c in list(sums.items()):
            if s+d<=e and s+d not in sums:sums[s+d]=c+(d,)
        if e in sums:
            assert sum(sums[e])==e and len(set(sums[e]))==len(sums[e])
            return sums[e]
    return None

def run(prefix,sg,cap,out):
    trial={j:factors(j) for j in range(1,cap+1,2)}
    sig_small={j:prod(geom(p,e) for p,e in ff) for j,ff in trial.items()}
    @lru_cache(None)
    def matches(n0,e0,root):
        n=n0
        nf={}
        for p in dict(factors(root)):
            a=0
            while n%p==0:a+=1;n//=p
            if a:nf[p]=a
        assert n==1
        sn=prod(geom(p,a) for p,a in nf.items())
        hits=[];count=0;abundant=0
        for i in range(1,cap//e0+1,2):
            count+=1;sigma=sn*sig_small[i];delta=1
            for p,b in trial[i]:
                a=nf.get(p,0)
                if a:
                    sigma*=geom(p,a+b)
                    delta*=geom(p,a)*geom(p,b)
            sigma,r=divmod(sigma,delta);assert not r
            N=n0*i;E=e0*i
            abundant+=sigma>2*N
            if sigma==2*N+E:hits.append((N,E))
        return count,abundant,hits
    rows=[];unique={};tot=Counter();ratios=set()
    for block in range(1,11):
        data=Path(f"{prefix}-{'p' if sg==1 else 'n'}{block}.txt").read_bytes()
        assert re.fullmatch(rb'[\s\d\[\],-]+',data)
        it=(int(z.group()) for z in re.finditer(rb'-?\d+',data))
        cc=Counter();last=(block-1)*10**6
        for v in it:
            k=sg*v
            assert last<k<=block*10**6;last=k
            m=next(it);points=[(next(it),next(it)) for _ in range(m)]
            assert len(set(points))==m and set((x,-y) for x,y in points)==set(points)
            cc['curves']+=1;cc['signed points']+=m
            for x,y in points:
                assert y*y-x**3==v
                if x<=0 or y<=0:continue
                root=x if sg==1 else y
                C=x**3 if sg==1 else y*y
                g=gcd(C,2*k); n0=C//g;e0=2*k//g
                if e0>cap or n0%2==0:continue
                cc['eligible positive points']+=1
                ratios.add((n0,e0))
                count,abun,hits=matches(n0,e0,root)
                cc['tested positive odd assignments']+=count
                cc['positive actual excess among assignments']+=abun
                for N,E in hits:
                    f=Fraction(C,N)
                    assert f*E==2*k and N*e0==E*n0
                    rows.append([k,x,y,N,E,f.numerator,f.denominator])
                    cc['matching rows']+=1
                    if N not in unique:
                        rep=omission(N,E)
                        unique[N]=(E,rep)
        tot+=cc
        print(block,sha256(data).hexdigest(),dict(cc),flush=True)
    body={'sign':sg,'cap':cap,'totals':dict(tot),'distinct_eligible_ratios':len(ratios),'rows':sorted(rows),
          'unique_inputs':[[n,e,list(coins) if coins is not None else None] for n,(e,coins) in sorted(unique.items())]}
    out.write_text(json.dumps(body,indent=1)+'\n')
    print('combined',tot,'distinct ratios',len(ratios),'unique actual inputs',len(unique),'nonsemiperfect',sum(coins is None for _,coins in unique.values()),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('prefix');p.add_argument('sign',type=int,choices=(-1,1));p.add_argument('out',type=Path);p.add_argument('--cap',default=1000,type=int)
    a=p.parse_args();run(a.prefix,a.sign,a.cap,a.out)

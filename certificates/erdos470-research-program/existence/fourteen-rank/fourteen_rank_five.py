"""All exponent axes for a rank-five excess-14 odd weird number with 3||N=3m²."""
from collections import Counter
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
import json,sys
import sympy as sp

E=14
inert=prod(q for q in sp.primerange(5,501) if q!=7 and pow(-21,(q-1)//2,q)==q-1)
@lru_cache(maxsize=30000)
def block(p,e):
    P=p**e
    return P,(p*P-1)//(p-1)

def run(p):
    stats=Counter()
    def lower_bound_axis(t,e,step,support):
        while True:
            z=block(t,e)[1]
            if 14%gcd(z,support)==0 and z%49 and gcd(z,inert)==1:
                return (t,e,step)
            e+=step
    def assess(box):
        n,s,U,D=3,4,4,3
        for t,e,step in box:
            P,V=block(t,e);n*=P;s*=V
            U*=t if step else V
            D*=t-1 if step else P
        assert U%3!=0 and D%3==0 and U!=2*D
        return n,s,U,D
    def split(box,rad,callback):
        i=min((i for i,z in enumerate(box) if z[2]),key=lambda i:box[i][0]**(box[i][1]+1))
        t,e,step=box[i]
        stats['max_exponent']=max(stats['max_exponent'],e)
        callback(box[:i]+((t,e,0),)+box[i+1:])
        callback(box[:i]+(lower_bound_axis(t,e+step,step,rad),)+box[i+1:])
    def potential(box,rad):
        stats['support_boxes']+=1
        n,s,U,D=assess(box)
        if s>=2*n:
            if s==2*n+14:
                result=dict(N=n,sigma=s,factors=[(3,1)]+[(p,e) for p,e,step in box])
                Path(__file__).with_name('ALERT-E14-RANK5.json').write_text(json.dumps(result))
                raise RuntimeError(result)
            return
        if U<2*D:return
        split(box,rad,lambda b:potential(b,rad))
    def variable(box):
        n,s,U,D=assess(box)
        stats['prefix_boxes']+=1
        if s>=2*n:return
        if U<2*D:
            lo=max(37,2*n//(2*n-s))
            hi=2*D//(2*D-U)
            if hi<lo:return
            if hi-lo<=8:
                stats['max_t_bound']=max(stats['max_t_bound'],hi)
                for t in range(lo+(1-lo)%6,hi+1,6):
                    if t==p or not sp.isprime(t):continue
                    rad=3*5*7*p*t
                    if any(not step and block(z,e)[1]%t==0 for z,e,step in box):continue
                    new=tuple(lower_bound_axis(z,e,step,rad) if step else (z,e,0) for z,e,step in box)
                    new+=(lower_bound_axis(t,4,6,rad),)
                    potential(new,rad)
                return
        assert any(step for _,_,step in box)
        split(box,3*5*7*p,variable)
    rad=3*5*7*p
    box=tuple(lower_bound_axis(t,e,step,rad) for t,e,step in ((5,2,2),(7,6,6),(p,6,6) if p%3==1 else (p,2,2)))
    variable(box)
    return stats

if __name__=='__main__':
    lo,hi=map(int,sys.argv[1:])
    total=Counter();peaks=Counter();rows=[]
    for p0 in sp.primerange(max(17,lo),min(1296,hi+1)):
        p=int(p0);st=run(p);rows.append((p,st))
        for k,v in st.items():
            if k.startswith('max_'):peaks[k]=max(peaks[k],v)
            else:total[k]+=v
    rec=dict(other_prime_interval=[lo,hi],primes=len(rows),counts=total,maxima=peaks,rows=rows)
    out=Path(__file__).with_name(f'fourteen-rank-five-{lo}-{hi}.json')
    out.write_text(json.dumps(rec));print(out.name,total,peaks,flush=True)

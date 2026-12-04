"""Independent box splitting for all five unbounded exponents at the two exceptional primes."""
from bisect import bisect_left,bisect_right
from collections import Counter
from math import prod
from pathlib import Path
import json
import sympy as sp

folder=Path(__file__).resolve().parent
SMALL=(1153,1163)
A,B=385,384

def solve(bases,a,b,k,stats):
    def visit(open_rows,fixed_a,fixed_b,chosen):
        stats['boxes']+=1
        if not open_rows:
            if fixed_b==fixed_a+k:
                yield tuple(chosen[p] for p in bases)
            return
        if fixed_b*prod(row[0] for row in open_rows)<=fixed_a*prod(row[0]-1 for row in open_rows):
            return
        lower_a=fixed_a*prod(row[2] for row in open_rows)
        lower_b=fixed_b*prod(row[3] for row in open_rows)
        if lower_b>=lower_a+k:
            if lower_b==lower_a+k:
                values=chosen|{p:e for p,e,w,s in open_rows}
                yield tuple(values[p] for p in bases)
            return
        # Split the coordinate with greatest relative remaining change, 1/(p^(e+1)-1).
        i=min(range(len(open_rows)),key=lambda j:open_rows[j][0]*open_rows[j][2])
        p,e,w,s=open_rows[i]
        stats['largest_lower_exponent_split']=max(stats['largest_lower_exponent_split'],e)
        others=open_rows[:i]+open_rows[i+1:]
        yield from visit(others,fixed_a*w,fixed_b*s,chosen|{p:e})
        yield from visit(others+[(p,e+1,p*w,p*s+1)],fixed_a,fixed_b,chosen)
    return list(visit([(p,1,p,p+1) for p in bases],a,b,{}))

def run(k,first=None):
    st=Counter();hits=[]
    high_a=A*prod(p-1 for p in SMALL);high_b=B*prod(SMALL)
    low_a=A*prod(SMALL);low_b=B*prod(p+1 for p in SMALL)
    u,v=2311,2333
    # Strict saturated upper bound on r after the two least possible large primes.
    a0=high_a*(u-1)*(v-1);b0=high_b*u*v
    cap=(a0-1)//(a0-b0)
    P=list(map(int,sp.primerange(u,cap+1)))
    for i,p in enumerate(P):
        if high_b*p**3<=high_a*(p-1)**3:break
        if first is not None and p!=first:continue
        st['first_primes']+=1
        for j in range(i+1,len(P)):
            q=P[j]
            if high_b*p*q*q<=high_a*(p-1)*(q-1)**2:break
            st['first_pairs']+=1
            ap=high_a*(p-1)*(q-1);bp=high_b*p*q
            upper=(ap-1)//(ap-bp)
            aq=low_a*p*q;bq=low_b*(p+1)*(q+1)
            lower=max(q+1,(bq-k+aq-bq-1)//(aq-bq))
            for r in P[bisect_left(P,lower):bisect_right(P,upper)]:
                st['supports']+=1
                bases=SMALL+(p,q,r)
                for exponents in solve(bases,A,B,k,st):
                    n=prod(p**e for p,e in zip(bases,exponents))
                    s=prod((p**(e+1)-1)//(p-1) for p,e in zip(bases,exponents))
                    assert B*s==A*n+k
                    row=[bases,exponents,str(n),str(s)];hits.append(row)
                    if k==385:
                        print('CANDIDATE',row,flush=True)
                        (folder/'ALERT-e2310-five.json').write_text(json.dumps(row))
    return dict(k=k,cap=cap,stats=st,hits=hits)

def main():
    plants=[]
    for bases,ee in [(SMALL+(2399,2801,8191),(3,4,2,3,4)),(SMALL+(2311,2333,75571),(1,2,3,4,1))]:
        assert all(sp.isprime(p) for p in bases)
        n=prod(p**e for p,e in zip(bases,ee))
        s=prod((p**(e+1)-1)//(p-1) for p,e in zip(bases,ee))
        from math import gcd
        g=gcd(n,s);b=pow(s//g,-1,n//g) or n//g;a=(b*s-g)//n
        st=Counter();found=solve(bases,a,b,g,st)
        assert ee in found
        plants.append(dict(bases=bases,exponents=ee,A=a,B=b,K=g,found=found,stats=st))
    real=run(385)
    data=dict(real=real,plants=plants)
    (folder/'exceptional-1155-five.json').write_text(json.dumps(data,indent=2)+'\n')
    print(real,flush=True)
if __name__=='__main__':main()

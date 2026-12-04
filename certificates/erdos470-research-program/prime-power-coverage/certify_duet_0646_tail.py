"""Explicit excess witnesses for both repeated terminal primes outside Duet's 300m sieve."""
from math import isqrt,prod
import json


def in_union(x,rows):
    return any(a<=x<=b for a,b in rows)


def main():
    cert=[]
    for b,q in ((2,322739827),(4,323725243)):
        assert all(q%d for d in range(2,isqrt(q)+1))
        ds=[1]
        for p,e in ((3,1),(5,1),(7,1),(11,1),(419,2),(4733,b)):
            ds=[d*p**i for d in ds for i in range(e+1)]
        ds=sorted(ds);h=ds[-1];s=sum(ds);n=h*q*q;e=s*(q*q+q+1)-2*n
        assert e>0 and s*(q+1)<2*h*q
        for t in (419,4733):
            assert sum(d for d in ds if h//d%t==0)*(q*q+q+1)<2*n//t
        rows=[(0,0)]
        layers=[rows]
        for d in ds:
            new=[]
            for x,y in sorted(rows+[(a+d,b+d) for a,b in rows]):
                if new and x<=new[-1][1]+1:
                    new[-1]=(new[-1][0],max(new[-1][1],y))
                else:
                    new.append((x,y))
            layers.append(new);rows=new
        assert in_union(e,rows)
        rem=e;parts=[]
        for i in reversed(range(len(ds))):
            if not in_union(rem,layers[i]):
                parts.append(ds[i]);rem-=ds[i]
        assert rem==0 and sum(parts)==e and len(set(parts))==len(parts)
        assert all(n%d==0 and 0<d<n for d in parts)
        cert.append(dict(q1=419,a=2,q2=4733,b=b,q3=q,c=2,N=n,E=e,
                         witness=parts))
    print(json.dumps(cert,indent=2))


if __name__=='__main__':
    main()

"""Prove the small groups, tangent tests, exact input/output tests and initial twin primes."""
from functools import cache
from math import gcd,isqrt,prod
import json
from pathlib import Path

data=json.loads(Path(__file__).with_name('twincards.json').read_text())
def trial(n):return n>=2 and all(n%j for j in range(2,isqrt(n)+1))
@cache
def certify(n):
    if n<1000:
        assert trial(n)
        return
    factors={int(q):e for q,e in data['certificates'][str(n)].items()}
    assert all(q<n and e>0 for q,e in factors.items()) and prod(q**e for q,e in factors.items())==n-1
    for q in factors:
        certify(q)
        assert any(pow(a,n-1,n)==1 and gcd(n,pow(a,(n-1)//q,n)-1)==1 for a in range(2,1000))

def F(x):return sum(x**j for j in range(13))
def groups(l):
    pairs=set()
    slopes=set()
    for x in range(1,l):
        v=F(x)%l
        if v:
            pairs.add((pow(x,12,l),v))
            slopes.add(sum(j*x**j for j in range(1,13))*pow(v,-1,l)%l)
    assert len(slopes)>=2
    H={(1,1)}
    for u,v in sorted(pairs):
        if (u,v) in H:continue
        old=tuple(H)
        a,b=u,v
        while (a,b) not in H:
            H.update((a*c%l,b*d%l) for c,d in old)
            a=a*u%l
            b=b*v%l
    return H

groups_small={l:groups(l) for l in range(5,170) if trial(l)}
exceptions={l:len(H) for l,H in groups_small.items() if len(H)!=(l-1)**2//gcd(12,l-1)}
assert exceptions=={7:2,13:1}
print('small ordinary-prime groups',len(groups_small),'exceptional orders',exceptions)
for r,p,raw,inp in data['seeds']:
    B=3**6*13*r**4*p**2
    S=1093*14*sum(r**j for j in range(5))*(p*p+p+1)
    assert gcd(B,S)==3 and (S-2*B+24)%72==0 and S%4==2 and S%9!=0
    assert all(q%13!=1 for q in (3,13,r,p))
    assert (B-15)%6==0 and all(B%q for q in (5,7,17))
    for t in [r,p,(B-15)//6,(B-3)//6]:certify(t)
    factors={int(q):e for q,e in raw.items()}
    assert prod(q**e for q,e in factors.items())==S
    def check_output(q):
        certify(q)
        assert q>3 and B%q
        assert pow(12*pow(B,-1,q),(q-1)//gcd(12,q-1),q)==1
    for q in factors:
        certify(q)
        if q>3:check_output(q)
    for l,H in groups_small.items():
        assert any((S*v-2*B*u+24)%l==0 and (B*u-3)%l and (B*u-15)%l for u,v in H)
    C,SC=B,S
    for key,rawf in inp.items():
        t=int(key)
        assert trial(t) and t>=11 and t!=17 and (B*S)%t and t%13!=1
        fac={int(q):e for q,e in rawf.items()}
        assert prod(q**e for q,e in fac.items())==F(t)
        for q in fac:check_output(q)
        C*=t**12
        SC*=F(t)
    assert SC<2*C-24 and gcd(C,SC)==3
    print('seed',(r,p),'twin primes',(B-15)//6,(B-3)//6,'planted',list(inp),
          'deficiency',2*C-SC,'digits of planted cofactor',len(str(C)))

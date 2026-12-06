"""Literal signed arithmetic examples for both-powered endpoint branches."""
from array import array
from itertools import combinations,product
from math import gcd

L=120_000
S=array('I',[0])*(L+1)
for t in range(1,L+1,2):
    for B in range(t,L+1,2*t):
        S[B]+=t

def check(B,s,q,r,a,b):
    X,Y=q**b,r**a
    sb=s*sum(q**i for i in range(b+1))
    E=sb*sum(r**i for i in range(a+1))-2*B*X*Y
    d=2*B-s
    D=2*B*X-sb
    if not 0<abs(E)<=s or min(d,D,D+E)<=0:
        return
    A=d*q-2*B
    K=2*B*(q-1)
    P=sum(r**i for i in range(a))
    C=s+(q-1)*E
    J=K-A*r
    assert gcd(B,q*r)==1 and A and D*(q-1)==A*X+s
    assert X*(J*P-A)==s*r*P+C
    if A<0:
        assert (2*B)//d==q and 2*B%d
        label='negative base'
    else:
        R=2*((K-1-A)//(2*A))+1
        assert r<=R
        if r<R:
            G=K-A*(R-2)
            assert X*(13*G-A)<=13*s*R+abs(C)
            label='strict interior'
        else:
            Z=A*s*r+J*C
            assert Z>0 and Z==(J*X-s*r)*(J*P-A)
            p=1+r+r*r
            while J*p<=A:
                p=p*r*r+r+1
            assert p<=P and X<=(s*r*p+C)//(J*p-A)
            label='largest odd endpoint'
    return label,E

cnt={}
first={}
for q,r in combinations((3,5,7,11,13,17,19),2):
    for B in range(1,L+1,2):
        if B%q==0 or B%r==0 or S[B]>=2*B:
            continue
        for a,b in product((3,5),(3,5)):
            resp=check(B,S[B],q,r,a,b)
            if not resp:
                continue
            label,E=resp
            key=(label,'positive' if E>0 else 'negative')
            cnt[key]=cnt.get(key,0)+1
            first.setdefault(key,(B,S[B],q,r,a,b,E))
print('actual signed controls counts',sorted(cnt.items()))
for k,v in sorted(first.items()):
    print(k,v)
assert cnt

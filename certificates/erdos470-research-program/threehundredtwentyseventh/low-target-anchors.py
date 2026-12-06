"""Independent literal check of the marked-layer law for odd divisors."""
from math import isqrt
LIMIT=120001
def divisors(n):
    r=[a for a in range(1,isqrt(n)+1) if n%a==0]
    return sorted(set(r+[n//a for a in r]))
def factor(n):
    z=n
    d={}
    for p in range(3,isqrt(n)+1,2):
        if p*p>z:break
        while z%p==0:d[p]=d.get(p,0)+1;z//=p
    if z>1:d[z]=1
    return d
def bits(coins,T):
    S=1
    mask=(1<<(T+1))-1
    for a in coins:
        if a<=T:S=(S|S<<a)&mask
    return S
def hits(S,t):
    return t>=0 and (S>>t)&1
sc=ab=0
for n in range(3,LIMIT,2):
    f=factor(n); ds=divisors(n); E=sum(ds)-2*n
    ts={t for t in (9,18,27,42,72,96,E) if 0<t<n and t<=180}
    for T in ts:
        H=1; A=[]
        for p,a in f.items():
            if 3*p>T:A.append(p)
            else:H*=p**a
        S=bits(divisors(H),T)
        one=[0]+A
        rep=(any(hits(S,T-z) for z in one) or
             any(hits(S,T-p-q) for i,p in enumerate(A) for q in A[i+1:]))
        assert rep==bool(hits(bits(ds[:-1],T),T)),(n,T,H,A)
        sc+=1;ab+=(T==E)
n=351351; H=4563; E=18
S=bits(divisors(H),E)
d={p:2*(n//p)-sum(divisors(n//p)) for p in factor(n)}
assert E==sum(divisors(n))-2*n and min(d.values())>0
assert all(not hits(S,E-x) for x in (0,7,11)) and hits(S,E-7-11)
print(sc,'literal odd target checks;',ab,'actual excess targets')
print(n,E,d,'both anchors necessary')

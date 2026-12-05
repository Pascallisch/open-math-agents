"""Independent replay of Duet's fixed 6477-case band and arbitrary-power holes."""
from math import gcd, isqrt

def divs(m):
    small=[d for d in range(1,isqrt(m)+1) if m%d==0];return small+[m//d for d in reversed(small) if d*d!=m]

def sums(ds):
    a=1
    for v in ds:a|=a<<v
    return a

def exponents(m):
    out=[];q=3
    while q*q<=m:
        a=0
        while m%q==0:m//=q;a+=1
        if a:out.append(a)
        q+=2
    if m>1:out.append(1)
    return out

ps=[p for p in range(3,3000,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
cores=[0,0]; cases=[0,0]; failures=[]
for M in range(15,3000,2):
    ds=divs(M); s=sum(ds[:-1]); A=sums(ds[:-1]); mask=(1<<(s+1))-1; absent=mask^A
    if s<20 or not A&2 or absent&(absent<<1) or absent&(absent<<2):continue
    low=absent&((1<<(s//2+1))-1);F=low.bit_length(); L=s-2*F+1
    if L<3:continue
    H=[i for i in range(F) if low>>i&1]
    j=int(s>=M);cores[j]+=1
    for p in ps:
        if p>min(M,L):break
        if M%p==0:continue
        cases[j]+=1
        # Rebuild proper rows without sorting or SymPy's divisor routine.
        P=A|(A<<M)
        for d in ds[:-1]:P|=P<<(p*d)
        K=M+(p+1)*s
        gap=(((1<<(K-2*F+1))-1)<<F)&~P
        hs=[h for h in H if 2*p>s-h and (0<p-h<M-s or p-h-(M-s) in H)]
        assert bool(gap)==bool(hs)
        if not hs:continue
        h=hs[0]; n=p+s-h
        assert j==0 and n<3*p<=min(p*p,p*M) and gap>>n&1
        fit=[]
        for a in (1,2,4):
            actual=divs(M*p**a)[:-1]
            small=[d for d in actual if d<=n]
            assert not (sums(small)>>n&1)
            fit.append(len(small))
        d=gcd(M,M+s)
        reason='core gcd' if n%d else 'core parity' if n%2 and any(e%2 for e in exponents(M)) else 'open'
        failures.append((M,p,h,n,d,reason,fit))
assert sum(cores)==40 and sum(cases)==6477 and len(failures)==7
assert all(x[5]=='core gcd' for x in failures)
print('deficient/nondeficient cores',cores,'cases',cases,'mismatches 0')
for f in failures:print(*f)

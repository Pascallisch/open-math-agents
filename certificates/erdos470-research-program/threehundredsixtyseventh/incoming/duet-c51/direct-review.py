"""Independent integer-only replay of C51 sample equations and local ledgers."""
from math import prod,isqrt

def factor(n):
    out={}
    for d in range(2,isqrt(n)+1):
        if d*d>n:break
        while n%d==0:
            out[d]=out.get(d,0)+1
            n//=d
    if n>1:out[n]=1
    return out

def sig(p,e):
    return (p**(e+1)-1)//(p-1)

def v(p,x):
    t=0
    while x%p==0:t+=1;x//=p
    return t

def leg(a,p):return pow(a%p,(p-1)//2,p)

def p1_check(p,a,n):
    assert p%8==7 and v(2,p+1)+v(2,a+1)==v(2,p**a*n*n+1)
    if a!=1:return
    s=prod(sig(l,b) for l,b in factor(n*n).items())
    D=3*n*n-2*s
    assert D>0
    assert D*p==2*s-3 and D*(p+1)==3*(n*n-1)

samples=[15,207,1023,2975,19359,147455,1207359,5017599]
T1=T4=T4b=P1=T5=0
for m in samples:
    f=factor(m)
    s=prod(sig(p,e) for p,e in f.items())
    o=[(p,e) for p,e in f.items() if e%2]
    Q=prod(p for p,e in o)
    assert 2*s==3*(m+1)
    n=isqrt(m//Q)
    assert Q*n*n==m
    assert o and m%8==Q%8==7
    T1+=1
    for p in factor(m+1):
        if p>2:
            assert leg(-Q,p)==1
    for p in factor(s):
        if p>3:
            assert (m+1)%p==0 and leg(-Q,p)==1
    T4+=1
    for p,e in o:
        assert sig(p,e)%(p+1)==0
        for q in factor(p+1):
            if q!=2 and (q!=3 or s%9==0):
                assert leg(Q//p,q)==1
                T4b+=1
    if len(o)==1:
        (p,e),=o
        p1_check(p,e,isqrt(m//p**e))
        P1+=1
    if m%5:
        assert v(5,m+1)==v(5,s)
        for p,e in f.items():
            a=p%5
            gate=(a==1 and (e+1)%5==0 or a==4 and e%2==1 or a in (2,3) and (e+1)%4==0)
            assert gate==(sig(p,e)%5==0)
        T5+=1
print('C51 literal equations',len(samples),'nonsquare parity',T1,'odd splitting',T4,'prime links',T4b,'one odd block',P1,'mod 5 ledger',T5)

for n2 in (1,4):
    table={}
    for s in range(5):
        table[s]=[p for p in range(1,5) if (2*(p+1)*s-3*(p*n2+1))%5==0]
    expected={0:[4],1:[4],2:[4],3:[4],4:[1,2,3,4]} if n2==1 else {0:[1],1:[],2:[2],3:[3],4:[]}
    assert table==expected
    print('n² mod 5',n2,'s to allowed p',table)

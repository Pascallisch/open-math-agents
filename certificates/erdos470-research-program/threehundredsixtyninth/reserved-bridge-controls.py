"""Literal reserved-coin and generalized two-hole seed controls."""
from math import isqrt,prod

def span(bits,l,h):
    assert l<=h
    mask=(1<<(h-l+1))-1
    return ((bits>>l)&mask)==mask

def bits(coins):
    assert len(coins)==len(set(coins))
    b=1
    for c in coins:b|=b<<c
    return b

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def ds(A):
    core_coins=[d for d in range(1,A+1) if A%d==0]
    T=sum(core_coins[:-1])
    assert bits(core_coins[:-1])==((1<<(T+1))-1)^(1<<2)^(1<<(T-2))
    return core_coins,T

# Abstract test with exact coefficient sets and row translations.
abstract=0
for T in range(6,17):
    for r in range(2,19):
        for W in range(r-1,2*r-1):
            seed=(1<<(W+1))-1
            for s in range(max(1,2*r-1-W),W+2):
                tot=W+T*r+s
                b=0
                for c in range(T+1):
                    if c!=2 and c!=T-2:b|=seed<<(c*r)
                b|=b<<s
                assert b==(1<<(tot+1))-1
                abstract+=1
print(abstract,'literal bounded abstract hard-row controls')

# Distinct real core divisors. Pick the whole q reserve by a separate
# direct subset reconstruction. This includes the promoted m=3 and
# a large m, as well as the p<A-2 case where p+2 is a central hole.
A=1365
core_coins,T=ds(A)
D=A-T
assert D==42
P=[p for p in range(T+4,(3*A-3*D-14)//2+1) if prime(p)]
p2=next(p for p in P if p+2 in P)
for p,q in ((1327,1361),(p2,p2+2)):
    assert prime(p) and prime(q)
    m=(D+4)//(q-p)+1
    if m==2:m=3
    eps=int(p<A-2)
    pref={0:()}
    for c in core_coins[:-1]:
        for x,v in list(pref.items()):
            if x+c<=m:pref.setdefault(x+c,(*v,c))
    g=(m+3+eps)*p
    shape=core_coins+[p*c for c in core_coins[:-1]]+[q*c for c in pref[m]]
    assert span(bits(shape),g,(T-2)*p-1)
    alltwo=core_coins+[p*c for c in core_coins[:-1]]+[q*c for c in core_coins[:-1]]
    C=sum(alltwo)
    assert span(bits(alltwo),g,C-g)
    print(A,'D',D,'p,q',p,q,'m',m,'epsilon',eps,'literal seed verified')

# Exact real hard row, as well as exact abundance with a large
# rank and all prime bases below p^2.
A,p,q,r=315,401,419,150001
core_coins,T=ds(A)
two=core_coins+[p*c for c in core_coins[:-1]]+[q*c for c in core_coins[:-1]]
g=7*p
W=sum(two)-2*g
s=A*p
assert all(c!=s for c in two)
assert W<2*r-1 and W+s>=2*r-1 and s<=W+1
three=two+[r*c for c in core_coins[:-1]]+[s]
assert span(bits(three),g,sum(three)-g)
P=[u for u in range(r,p*p,2) if prime(u)]
prefix=[p,q,*P[:725]]
n=A*prod(prefix)
sigma=sum(core_coins)*prod(x+1 for x in prefix)
last=prefix[-1]
assert sigma>2*n and sigma//(last+1)<2*(n//last)
assert r==prefix[2] and last==158633
print(A,p,q,r,'W',W,'reserve',s,'literal three-row interval verified')
print('abundant at',len(prefix),'fresh primes','last',last,'N digits',len(str(n)),'E>g',sigma-2*n>g)

# A hard composite row p^2 occurring before the first far prime.
A,p,q=315,331,337
assert prime(p) and prime(q)
core_coins,T=ds(A)
D=A-T
g=6*p
beta_n,beta_d=4,3
assert 2*beta_n*p<=beta_d*(3*A-3*D-14)
two=core_coins+[p*c for c in core_coins[:-1]]+[q*c for c in core_coins[:-1]]
W=sum(two)-2*g
s=A*p
P=[u for u in range(130001,(beta_n*p*p-1)//beta_d+1,2) if prime(u)]
assert p*p<P[0] and W<2*p*p-1 and W+s>=2*p*p-1
assert span(bits(two+[p*p*c for c in core_coins[:-1]]+[s]),g,sum(two)+p*p*T+s-g)

n=A*p*p*q
sigma=sum(core_coins)*(p*p+p+1)*(q+1)
for j,x in enumerate(P,1):
    n*=x
    sigma*=x+1
    if sigma>2*n:break
else:raise AssertionError('not abundant')
assert sigma-2*n>g
assert sigma//(x+1)<2*(n//x)
print('beyond p² control',A,p,q,'first failed weight',p*p,'W',W,'Ap',s,
      'first far prime',P[0],'abundant at',j+2,'fresh primes','last',x)

# Verify the actual distinct replacement construction for a small
# support crossing p^2. The p^3 row forces the third-occurrence case.
from itertools import product
support=[p,q,P[0],P[-1]]
divisors={prod(u**e for u,e in zip(support,v)):v
          for v in product(range(5),range(3),range(3),range(3))}
L=prod(support)
third=checked=0
for b,v in divisors.items():
    if b<=max(support) or sum(v)<2:continue
    occ=[u for u,e in zip(support,v) for _ in range(e)]
    z,y=occ[-1],occ[-2]
    subs=[]
    for u,e in zip(support,v):
        if e:small=b//u
        elif u<z:small=b//z*u
        elif u<z*y:small=b//(z*y)*u
        else:
            small=b//(z*y*occ[-3])*u
            third+=1
        assert small in divisors and small<b
        assert beta_n*small*u>=beta_d*b
        subs.append(small)
    assert len(set(subs))==len(support)
    assert beta_n*sum(subs)*L>=beta_d*b*sum(L//u for u in support)
    checked+=1
assert third
print('replacement controls',checked,'composite weights;',third,'third-occurrence uses')

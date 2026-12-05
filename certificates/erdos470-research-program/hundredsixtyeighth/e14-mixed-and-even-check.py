#!/usr/bin/env python3
"""Exact-height cover of the remaining exponent parity profiles, E=14."""
from fractions import Fraction as F
from math import isqrt,prod

P=(5,7,89,97)
MIX=(2,4,2,4)
SQR=(2,12,2,36)
T=F(3,2)
SAT=prod(F(p,p-1) for p in P)
assert SAT==F(302155,202752)
def prime(p):return p>1 and all(p%x for x in range(2,isqrt(p)+1))
def I(p,e):return F(p**(e+1)-1,p**e*(p-1))
def excess(ps,es):
    return prod(p**e for p,e in zip(ps,es))*(2*prod(I(p,e) for p,e in zip(ps,es))-3)
def one_supply(q,square=False):
    if q%7==1 and (not square or q%4==1):return (6,14)
    if q%3==2 and q%7 in (2,4) and pow(q,3,49)!=1:return (2,6)
    return None
def box(ps,low,step,final=False):
    stack=[(low,(1<<len(ps))-1)]
    hi_def=None; calls=0
    while stack:
        es,free=stack.pop()
        calls+=1
        if calls>100000:
            raise RuntimeError('Unclassified box: not an exclusion')
        vals=[I(p,e) for p,e in zip(ps,es)]
        lo=prod(vals)
        hi=prod(F(p,p-1) if free>>j&1 else vals[j] for j,p in enumerate(ps))
        assert lo!=T and hi!=T
        if hi<T:
            if hi_def is None or hi>hi_def:hi_def=hi
            continue
        if not final and lo>T:continue
        if final:
            v=prod(p**e for p,e in zip(ps,es))*(2*lo-3)
            if v>7:continue
        if not free:
            if not final:raise RuntimeError('Unexpected undecided fixed prefix')
            if v==7:raise ArithmeticError(('Exact E14 equality',ps,es))
            continue
        i=min((j for j in range(len(ps)) if free>>j&1),key=lambda j:ps[j]**(es[j]+1))
        higher=es[:i]+(es[i]+step[i],)+es[i+1:]
        stack.extend([(es,free^1<<i),(higher,free)])
    return hi_def,calls
def ceiling(U):return 3/(3-2*U)
def ch21(p):return (1 if p%3==1 else -1)*(1 if p%7 in (1,2,4) else -1)
def sfactors(n):
    fs=[]; p=2
    while p*p<=n:
        if n%p==0:
            fs.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:fs.append(n)
    return fs
def no_supply_odd(q):
    return q%24==19 and q%7 in (2,4,5) and all(
        p not in (*P,2,3) and ch21(p)==1 for p in sfactors((q+1)//4))

# Mixed, odd q is the unique 7 supplier. The audited q≥7027 lemma applies.
M=SAT*F(7027,7026);Rcap=1+M/(T-M)
assert Rcap==F(2136803328,13560143)
amin=prod(I(p,e) for p,e in zip(P,MIX))
R=[r for r in range(17,158) if r<Rcap and r not in P and prime(r) and amin*I(r,2)<T]
pc=tc=pairs=0
for r in R:
    U,n=box((*P,r),(*MIX,2),(2,)*5);pc+=n
    if U is None:continue
    hi=ceiling(U)
    for q in range(7027,int(hi)+1,2):
        if q>=hi or q==r or q%168!=139 or q%49==48 or not prime(q):continue
        _,n=box((*P,r,q),(*MIX,2,1),(2,2,2,2,2,4),True)
        tc+=n;pairs+=1
assert (len(R),pc,pairs,tc)==(16,50,11,81)
print('mixed odd supplier:',len(R),pc,pairs,tc)

# Mixed, even r is the unique supplier. The odd q is constrained by q+1.
assert [q for q in range(19,163,24) if prime(q) and no_supply_odd(q)]==[67]
assert excess((*P,67),(*MIX,1))>7
M=SAT*F(163,162);Rcap=1+M/(T-M)
assert Rcap==F(49268736,17471)
R=[r for r in range(17,int(Rcap)+1) if r<Rcap and r not in P and prime(r)
   and one_supply(r) and amin*I(r,one_supply(r)[0])<T]
pc=tc=pairs=0
for r in R:
    m,h=one_supply(r)
    U,n=box((*P,r),(*MIX,m),(2,2,2,2,h));pc+=n
    if U is None:continue
    hi=ceiling(U)
    for q in range(163,int(hi)+1,24):
        if q>=hi or q==r or not prime(q) or not no_supply_odd(q):continue
        _,n=box((*P,r,q),(*MIX,m,1),(2,2,2,2,h,2),True)
        tc+=n;pairs+=1
assert (len(R),pc,pairs,tc)==(120,134,187,945)
print('mixed even supplier:',len(R),pc,pairs,tc)

# Both fresh exponents even; use actual inert mandatory-output primes.
bad={23:79,53:409,107:13,113:44983,137:73,179:4603,191:13,197:29,233:7789,281:29}
small=[q for q in range(17,317) if q not in P and prime(q) and one_supply(q,True)]
assert set(small)==set(bad)|{29,149}
for q,p in bad.items():
    first,step=one_supply(q,True)
    rep=(q**(first+1)-1)//(q-1)
    assert rep%7==0 and (rep//7)%p==0
    assert prime(p) and pow((-21)%p,(p-1)//2,p)==p-1
assert excess((*P,29),(*SQR,6))>7
U,n0=box((*P,149),(*SQR,2),(2,2,2,2,6))
hi=ceiling(U);assert hi==F(639360000,60451)
sm=prod(I(p,e) for p,e in zip(P,SQR))
# Swap the roles of the axes to bound the partner for the exceptional fixed supplier.
R=[r for r in range(17,int(hi)+1) if r<hi and prime(r) and r not in (*P,149) and sm*I(r,2)<T]
tc=0
for r in R:
    _,n=box((*P,149,r),(*SQR,2,2),(2,2,2,2,6,2),True)
    tc+=n
assert (n0,len(R),tc)==(5,1268,3864)
print('both even q=149:',n0,len(R),tc)
M=SAT*F(317,316);Rcap=1+M/(T-M)
assert Rcap==F(96104448,321313)
R=[r for r in range(17,int(Rcap)+1) if r<Rcap and r not in P and prime(r) and sm*I(r,2)<T]
pc=tc=pairs=0
for r in R:
    U,n=box((*P,r),(*SQR,2),(2,)*5);pc+=n
    if U is None:continue
    hi=ceiling(U)
    for q in range(317,int(hi)+1,2):
        if q>=hi or q==r or not prime(q) or not one_supply(q,True):continue
        m,h=one_supply(q,True)
        _,n=box((*P,r,q),(*SQR,2,m),(2,2,2,2,2,h),True)
        tc+=n;pairs+=1
assert (len(R),pc,pairs,tc)==(41,75,1164,4032)
print('both even q>=317:',len(R),pc,pairs,tc)

# No fresh base, or one with either parity, using the prior audited supplier bounds.
assert SAT<T and SAT*F(7027,7026)<T and SAT*F(317,316)<T
_,on=box((*P,149),(*SQR,2),(2,2,2,2,6),True)
assert on==5
print('At most one fresh base: sole remaining q=149 has',on,'terminal nodes.')

# Repeat the rank-independent spacing arithmetic of Team Nonexistence.
# A0 * 17^2 is a safe size floor when the normalized bracket is positive.
A0=prod(p**e for p,e in zip(P,SQR))
assert A0*17**2*(2*sm*I(67,2)-3)>7
B=A0*71**2
SB=prod(sum(p**i for i in range(e+1)) for p,e in zip((*P,71),(*SQR,2)))
lead=2*SB-3*B
f=lambda z:lead*z*z+2*SB*z+2*SB
assert lead<0 and f(1)>7 and f(2776)>7 and f(2777)<=7
print('Rank-independent square bounds: fresh primes >=71, and 71 requires partner >2776.')

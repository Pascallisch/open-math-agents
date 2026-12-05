"""Director independent replay of Claude Duet J2 and exact C rectangle corners."""
from fractions import Fraction
from itertools import combinations
from math import gcd,isqrt
def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))
def bits_proper(n):
    ds=sorted({d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)}-{n})
    p=1
    for d in ds:p|=p<<d
    return p,sum(ds)
def data(X,g=None):
    p,s=bits_proper(X)
    if g is None:g=1+max(j for j in range(s//2+1) if not(p>>j&1))
    L=s-2*g+1
    mask=(1<<L)-1
    assert (p>>g)&mask==mask
    low=[j for j in range(g+1) if p>>j&1]
    D=max(y-x for x,y in zip(low,low[1:])) if len(low)>1 else 1
    return s,g,L,D
def cond(X,s,g,L,D,q,r):
    delta=r-q
    k=max(0,(q-L+delta-1)//delta)
    F=q*(2*g+k)+g*(delta+1)
    J=(1+q+r)*s-2*F+1
    A=(X+s)*(1+q+r)-2*F+1
    ok=(delta<=L and k<=s-2*g and max(q-1,delta-1)*X<=J and r*s>=F and q*r*D<=A and q*r*(s-2*g)>=(X+s)*(1+q+r))
    return ok,F,k
X=105
s,g,L,D=data(X)
pairs=0
for q,r in combinations([p for p in range(83,200) if prime(p) and X%p],2):
    ok,F,k=cond(X,s,g,L,D,q,r)
    if not ok:continue
    B,S=bits_proper(X*q*r)
    mask=(1<<(S-2*F+1))-1
    assert (B>>F)&mask==mask
    pairs+=1
assert pairs==67
print("Duet's 67 exact-small cases replayed, X,s,g,L,Delta",X,s,g,L,D)
X=906465
s,g,L,D=data(X,92)
assert (s,g,L,D)==(786975,92,786792,2)
assert gcd(2*X,X+s)==210
P,Q=393401,1300000
K=(Q-L+1)//2
assert K<=s-2*g and L+1<=2*P and 2*(368+K)<s
assert 2*s-2*(368+K)>max(X,2*(X-s))
assert (s-2*g)*P*P>(X+s)*(2*P+1)
S=X+s
for high,q in ((False,P),(False,L),(True,L),(True,Q)):
    for d in (2,L):
        fa=184 if not high else 185+Fraction(q-L,d)
        margin=S*(1+2*q+d)-2*q*(q+d)-2*q*fa-184*(d+1)
        assert margin>0
        print("product-fold corner",high,q,d,margin)
cap=Q*(184+K)+92*(L+1)
assert cap<334000000000
assert Fraction(368,P)<Fraction(1,5)
assert Fraction(1,2)+Fraction(369-Fraction(L,2),Q)<Fraction(1,5)
assert Fraction(3900000,5)<s-Fraction(2,5)
assert 4*s-Fraction(2,5)>X
q,r=1000003,1000033
assert prime(q) and prime(r)
ok,F,k=cond(X,s,g,L,D,q,r)
assert ok and F==7292024728 and k==7108
print("countercell to stated F estimate",q,r,F,k)
print("rigorous global F upper",cap,"; safe later-prime ceiling",3900000)
bit,actual=bits_proper(X)
assert actual==s
holes={j for j in range(g) if not (bit>>j)&1}
assert holes=={2,14,17,70,73,85,88,91}
holes|={s-j for j in holes.copy()}
assert all(j+2 not in holes for j in holes)
assert s*P>4 and 4*s-2*g+1>X and L//3*2==524528
# Exhaust all distinct spacings of the proposed repair in small toy intervals.
for width in range(4,25):
    for q in range((width//2)+1,width+1):
        for delta in range(1,width+1):
            r=q+delta
            if r<=width:
                assert 0<r<2*q and max(r,2*q-r)<=width
            if delta>=2*q-width:
                assert 0<delta<2*q and max(delta,2*q-delta)<=width
print("certified low and reflected holes, no hole-distance 2:",sorted(j for j in holes if j<g))

W0=X*P*(P+2)
threshold=(s*P*(P+2)-183)//2
assert W0==140289176831443395 and threshold==60898145508610371
assert 2*(X-s)*W0+183*X<X*W0
assert (W0-393)*210>52*4*W0
print("remaining distinct primes >=53, each strictly above",threshold)

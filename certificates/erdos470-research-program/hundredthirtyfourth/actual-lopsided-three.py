"""Small exact check of an actual 3-terminal excess with every 2-terminal prefix deficient."""
from math import prod
# Deterministic 64-bit primality, and independent immutable previous anchor control.
def prime(n):
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    assert n<2**64
    s=0; d=n-1
    while d%2==0:s+=1;d//=2
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        v=pow(a,d,n)
        if v in (1,n-1):continue
        for _ in range(s-1):
            v=v*v%n
            if v==n-1:break
        else:return False
    return True
X=9405; G=45; d=90; F=8
Y=29169504045
P,Q,R=658211209,42665949449,6582112090019
fac=((3,2),(5,1),(11,1),(19,1),(211,1),(14699,1),(P,1),(Q,1),(R,1))
assert len({p for p,e in fac})==len(fac) and all(prime(p) for p,e in fac)
assert prod(p**e for p,e in fac[:-3])==Y
S=prod((p**(e+1)-1)//(p-1) for p,e in fac[:-3])
assert S==2*Y-d
W=S-Y-2*F+1
m=Y//G
t=P-m
eta=d*(t+1)+2*F-1
assert t>=2 and eta>=P and W>=2*P
from fractions import Fraction
assert Fraction(Q,P)<=min(Fraction(X-d,2),m-1)<Fraction(R,P)
Z=Y*P*Q
D=2*Z-S*(P+1)*(Q+1)
assert D==17639373690 and 0<D+2*F-1<P*Q
N=Z*R
E=S*(P+1)*(Q+1)*(R+1)-2*N
assert N==5391889797021493546679932228564366702100055
assert E==1638346275838051332350115799890
coins=[1330258331021851057988056878081,273057731990397692946635895615,
31522709265920641184551110855,3502523251768960131616790095,
4570703054154893578234405,337756720606098983785707,65181121520475242484961,
5925556501861385680451,673673492050710963603,65502346580861632695,
2133299391487760045,349085354970724371,1881525704751451,87079368317073,
4583124648267,187590194565,12506012971,3291056045,307047411,139567005,
1984455,279281,285,171,11,15]
assert len(set(coins))==len(coins)==26
assert all(1<=z<N and N%z==0 for z in coins)
assert sum(coins)==E
print('genuine lopsided 3-terminal control, D(Y P Q)=',D,'E(final)=',E, 'coins=',len(coins))

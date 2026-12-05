"""Finite, rigorous check of Lemma 7's condition C(p,m) for every m = 3 * (other three primes)^(>=1).
C(p,m): p^2 Delta(P(m)) <= p s_m + sigma(m) - 183   (F <= 92 throughout the family).
term(x)/m = 1/r + sum_{1<r'<=r, r'|m} 1/r' - (I(m)-1) for x = m/r; term(x) <= x always.
So divisors x = m/r with r > R* are automatic, and for r <= R* the relevant divisor set stabilizes
once each exponent e_q reaches T_q = 1 + max{t : q^t <= R*}; larger exponents only raise I(m),
which lowers every term and raises the right side. Hence checking exponents 1..T_q is exhaustive."""
from fractions import Fraction as Fr
from itertools import product
from math import prod
def divs_f(f):
    ds=[1]
    for p,a in f:ds=[d*p**i for d in ds for i in range(a+1)]
    return sorted(ds)
P=[5,7,89,97]
for p in P:
    oth=[q for q in P if q!=p]
    m0=3*prod(oth);I0=Fr(prod((q+1) for q in [3]+oth),m0)
    kap=((p+1)*I0-p)/p**2
    # need m/r <= kap*m - 183/p^2 for automatic r: r >= R* where 1/R* = kap - 183/(p^2 m0)
    Rstar=int(1/(kap-Fr(183,p*p*m0)))+1
    T={q:1 for q in oth}
    for q in oth:
        t=0
        while q**(t+1)<=Rstar:t+=1
        T[q]=t+1
    worst=None;ok=True;n=0
    for ex in product(*[range(1,T[q]+1) for q in oth]):
        f=[(3,1)]+list(zip(oth,ex));m=prod(q**a for q,a in f);ds=divs_f(f)
        S=sum(ds);s=S-m
        pre=0;D=0
        for x in ds[:-1]:
            D=max(D,x-pre);pre+=x
        lhs=p*p*D;rhs=p*s+S-183
        n+=1;ok&=lhs<=rhs
        mar=Fr(rhs-lhs,m)
        if worst is None or mar<worst[0]:worst=(mar,ex)
    print('raise %d: R*=%d, exponent caps %s, %d patterns, C(p,m) holds: %s, min margin %.4f*m at %s'%(p,Rstar,T,n,ok,float(worst[0]),worst[1]))

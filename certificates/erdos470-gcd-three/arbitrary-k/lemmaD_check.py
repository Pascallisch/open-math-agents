# Lemma D check: odd deficient h with G(h), s(h)>=30, fresh prime p<=s-5  =>  G(hp).
# h runs over 105*m (m odd, m<=MM); pairs limited by sigma(hp)<=LIM. Also escape scan q in (s-5, s+60].
import sys
from fractions import Fraction as F
from sympy import divisors, primerange, divisor_sigma as S
def holes(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    m=((1<<(s+1))-1)&~B; return s,m
def G(n):
    s,m=holes(n); return s>=4 and m==((1<<2)|(1<<(s-2)))
MM=int(sys.argv[1]); LIM=int(sys.argv[2])
hs=[]
for m in range(1,MM+1,2):
    h=105*m; sg=int(S(h))
    if sg<2*h and G(h): hs.append(h)
print("deficient G(h), h=105m, m<=%d:"%MM,len(hs),flush=True)
mx=max(F(2*h-int(S(h)),int(S(h))-h) for h in hs); print("max d/s",mx,float(mx),"bound 18/87",float(F(18,87)),flush=True)
tot=fail=0; esc_good=[]; esc_tot=0
for h in hs:
    sg=int(S(h)); s=sg-h
    for p in primerange(11,s-4):
        if h%p==0: continue
        if sg*(p+1)>LIM: break
        tot+=1
        if not G(h*p): fail+=1; print("LEMMA D FAIL",h,p,flush=True)
    for q in primerange(s-4,s+61):
        if h%q==0 or sg*(q+1)>LIM: continue
        esc_tot+=1
        if G(h*q): esc_good.append((h,q,q-s))
print("Lemma D pairs",tot,"fail",fail)
print("escape pairs q in (s-5,s+60]:",esc_tot,"with G(hq):",esc_good)

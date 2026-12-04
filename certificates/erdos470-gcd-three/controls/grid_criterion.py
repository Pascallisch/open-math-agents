"""Claude Duet, E470-C1. Independent test of the director's divisor-grid criterion.
For odd h and prime p not dividing h (p < h): C = {d/p^k >= p : d | h, k >= 0} (exact rationals), omitting c = h
for proper sums.  For each c, L_b = least j>=0 with b/p^j < c, and the criterion asks
    sum_{b|h} b * p^(1-L_b) / (p-1)  >  c   for every c in C.
Empirical side: proper non-sums of h*p^a for two consecutive large a.  "Fills" means the lower-half non-sums agree
at a and a+1 (bounded gaps); "drifts" means a new lower-half non-sum appears at the larger exponent.
usage: python3 -I grid_criterion.py HMAX"""
import sys
from fractions import Fraction as F
from sympy import divisors, isprime
def nonsums_lower(n,full=False):
    ds=divisors(n) if full else divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    miss=((1<<(s//2+1))-1)&~B; cnt=miss.bit_count(); out=[]
    while miss and len(out)<40: out.append((miss&-miss).bit_length()-1); miss&=miss-1
    return (cnt,out)
def criterion(h,p):
    D=divisors(h); worst=None; eq=False
    for d in D:
        k=0
        while F(d,p**k)>=p:
            c=F(d,p**k)
            if c!=h:
                tot=F(0)
                for b in D:
                    L=0
                    while F(b,p**L)>=c: L+=1
                    tot+=F(b*p,(p**L)*(p-1))
                m=tot-c
                if worst is None or m<worst: worst=m
                if m==0: eq=True
            k+=1
    return worst,eq
HMAX=int(sys.argv[1]); rows=[]; agree=dis=0; nofin=0
for h in range(3,HMAX+1,2):
    for p in (3,5,7,11,13,17,19):
        if h%p==0 or p>=h: continue
        a=1
        while p**a<60*h: a+=1
        l1=nonsums_lower(h*p**a); l2=nonsums_lower(h*p**(a+1))
        fills = (l1==l2)
        # infinite grid {b p^j}: subset sums of its elements <= X have no hole in [X/4, X/2]
        X=h*p**a; els=[b*p**j for b in divisors(h) for j in range(a+1) if b*p**j<=X]
        Bg=1
        for e in els: Bg|=Bg<<e
        lo=X//(4*p); win=(((1<<(X//2+1))-1)>>lo)<<lo
        if (win&~Bg)!=0:
            nofin+=1; continue
        w,eq=criterion(h,p)
        pred = (w is None) or (w>0)
        print("PAIR h=%d p=%d a=%d p_smallest=%s fills=%s margin=%s"%(h,p,a,all(h%q for q in range(3,p,2)),fills,w),flush=True)
        if pred==fills: agree+=1
        else:
            dis+=1; print("DISAGREE h=%d p=%d a=%d fills=%s criterion_margin=%s equality=%s lower=%s | %s"%(h,p,a,fills,w,eq,(l1[0],l1[1][:8]),(l2[0],l2[1][:8])),flush=True)
        if eq: print("EQUALITY h=%d p=%d fills=%s"%(h,p,fills),flush=True)
    print("done h",h,flush=True)
print("pairs with finite-complement grid tested",agree+dis,"agree",agree,"disagree",dis,"; pairs skipped (grid not finite-complement at this a):",nofin)

# Corollary check on deficient G cores h=105m (m odd <= MM): every fresh prime q with h*q^b abundant.
# Claims: (1) d>=3 and s>=30 force q < 2h/d <= s-5 (no escape), so Lemma D + propagation give G(hq^b);
# (2) the digit certificate r=sigma-dq in Y(h) fails only for q in {(sigma-2)/d,(h+2)/d,(s-2)/d,(sigma-h-2)/d} or s/d<q<h/d.
import sys
from sympy import divisors, primerange, divisor_sigma as S
def G(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for x in ds: B|=B<<x
    return s>=4 and (((1<<(s+1))-1)&~B)==((1<<2)|(1<<(s-2)))
MM=int(sys.argv[1]); cores=0; pairs=0; esc=0; uncert=[]
for m in range(1,MM+1,2):
    h=105*m; sg=int(S(h))
    if sg>=2*h or not G(h): continue
    s=sg-h; d=2*h-sg; cores+=1
    B=1
    for x in divisors(h): B|=B<<x
    for q in primerange(3,(2*h)//d+2):
        if h%q==0: continue
        if sg*(q+1)<=2*h*q and sg*(q*q+q+1)<=2*h*q*q: continue   # no abundant exponent up to b=2... (abundance is monotone in b)
        pairs+=1
        if q>s-5: esc+=1; print("ESCAPE",h,q)
        r=sg-d*q
        ok = r>=0 and (B>>r)&1
        if not ok:
            uncert.append((h,q,r, 'central' if s<r<h else ('hole' if r>=0 else 'neg')))
print("G cores",cores,"terminal primes with an abundant power",pairs,"escapes",esc)
print("not certified by r:",len(uncert),uncert[:30])

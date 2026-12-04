"""Claude Duet, E470-C1. First fresh-prime step for ABUNDANT c with G(c).
Conjecture tested: for odd abundant c with G(c) (proper sums = [0,s] minus {2,s-2}) and a fresh prime p <= s-5,
G(cp) holds  <=>  sigma(c) >= 2p+2 and sigma(c) != 2p+4.
Predicted extra non-sums when it fails: [p+sigma+1, 3p-1], p+sigma-2, 3p+2 and their complements.
Exact big-int bitsets.  usage: python3 -I first_step.py CMAX"""
import sys
from sympy import divisors, divisor_sigma, primerange, isprime
def holes(n,cap=12):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    miss=((1<<(s+1))-1)&~B; cnt=miss.bit_count(); out=[]
    while miss and len(out)<cap: out.append((miss&-miss).bit_length()-1); miss&=miss-1
    return s,cnt,out
def G(n):
    s,cnt,out=holes(n,3); return cnt==2 and out==[2,s-2]
CMAX=int(sys.argv[1]); tested=agree=0; cs=[]
for c in range(3,CMAX+1,2):
    sig=int(divisor_sigma(c))
    if sig<=2*c: continue
    if not G(c): continue
    cs.append(c)
print("odd abundant c<=%d with G(c):"%CMAX,len(cs),cs[:20],flush=True)
for c in cs:
    sig=int(divisor_sigma(c)); s=sig-c
    ps=[p for p in primerange(max(3,(sig-2)//2-40),s-4) if c%p]
    ps+= [p for p in primerange(3,min(200,s-4)) if c%p][:6]
    for p in sorted(set(ps)):
        if sig*(p+1)>6*10**7: continue
        pred = sig>=2*p+2 and sig!=2*p+4
        sp,cnt,out=holes(c*p)
        ok = cnt==2 and out==[2,sp-2]
        tested+=1; agree+=(ok==pred)
        if ok!=pred: print("MISMATCH c=%d p=%d sigma=%d 2p+2=%d G=%s holes=%s"%(c,p,sig,2*p+2,ok,out),flush=True)
        elif not ok and tested<=400 and (c,p)==(c,ps[0]): pass
    print("c=%d sigma=%d s=%d bad-prime window ((sigma-2)/2, s-5] = (%d, %d]"%(c,sig,s,(sig-2)//2,s-5),flush=True)
print("pairs tested",tested,"agree",agree,flush=True)

"""Claude Duet, E470-C1: exhaustive small-range test of the lead's proposed prime-power lift.
Hypothesis: h odd deficient, s = sigma(h)-h, proper-divisor sums of h cover [g, s-g], s >= 2g+1,
p odd prime not dividing h, p <= s-2g+1, h <= p+s-2g+1, (g-1)p <= h+s-2g+1.
Claim: for every a >= 1 the proper-divisor sums of h*p^a cover [g, s(h p^a) - g].
usage: python3 -I lift_test.py HMAX NMAX"""
import sys
from math import isqrt
from multiprocessing import Pool
HMAX=int(sys.argv[1]); NMAX=int(sys.argv[2]); MODE=sys.argv[3] if len(sys.argv)>3 else "claim"
def isprime(n): return n>1 and all(n%q for q in range(2,isqrt(n)+1))
def divs(n):
    ds=[]
    for i in range(1,isqrt(n)+1):
        if n%i==0: ds+= [i] if i*i==n else [i,n//i]
    return sorted(ds)
def sums(ds,tot):
    m=1
    for d in ds: m|=m<<d
    return m
def first_gap_from(m,lo,hi):
    # smallest x in [lo,hi] not in m, or None
    seg=(m>>lo)&((1<<(hi-lo+1))-1)
    inv=~seg&((1<<(hi-lo+1))-1)
    if not inv: return None
    return lo+((inv&-inv).bit_length()-1)
def work(h):
    out=[]; tested=0
    ds=divs(h); sig=sum(ds); s=sig-h
    if sig>=2*h or s<3: return tested,out
    m=sums(ds[:-1],s)
    # minimal g with [g,s-g] covered
    g=None
    for gg in range(0,(s-1)//2+1):
        if first_gap_from(m,gg,s-gg) is None: g=gg; break
    if g is None: return tested,out
    for G in sorted({g,g+1,g+2}):
        if s<2*G+1 or first_gap_from(m,G,s-G) is not None: continue
        for p in range(3,(s-2*G+2) if MODE!='viol1' else (s-2*G+2+40),2):
            if h%p==0 or not isprime(p): continue
            c1=p<=s-2*G+1; c2=h<=p+s-2*G+1; c3=(G-1)*p<=h+s-2*G+1
            if MODE=="claim" and not (c1 and c2 and c3): continue
            if MODE=="viol1" and not (not c1 and c2 and c3): continue
            if MODE=="viol2" and not (c1 and c3 and not c2 and h<=p+s-2*G+1+40): continue
            if MODE=="viol3" and not (c1 and c2 and not c3 and (G-1)*p<=h+s-2*G+1+40): continue
            pa=p
            while h*pa<=NMAX:
                N=h*pa; dN=divs(N); sN=sum(dN)-N
                mN=sums(dN[:-1],sN); tested+=1
                x=first_gap_from(mN,G,sN-G)
                if x is not None: out.append((h,G,p,pa,x))
                pa*=p
    return tested,out
if __name__=='__main__':
    with Pool(4) as pool:
        T=0; bad=[]
        for t,o in pool.imap_unordered(work, range(1,HMAX+1,2), chunksize=8):
            T+=t; bad+=o
            for b in o: print("FAIL h=%d g=%d p=%d p^a=%d first uncovered %d"%b, flush=True)
    print(f"h odd <= {HMAX}, h*p^a <= {NMAX}: lifts tested {T}, failures {len(bad)}")

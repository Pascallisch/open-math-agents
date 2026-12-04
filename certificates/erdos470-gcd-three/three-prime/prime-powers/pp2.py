"""Claude Duet, E470-C1. Primitive abundant N = 1155*q1^a*q2^b*q3^c, q1<q2<q3 primes > 11, exponents 1..EMAX,
not all 1.  Primitive = N/q deficient for each q in {q1,q2,q3}.  Exact integer arithmetic.
 - c = 1: every condition is linear in q3 -> an interval; cases are counted with a prime sieve, and E = S2 - d2*q3
   is classified by c_E exactly as in t3_full.py.  Cases are written out for the DFS witness check.
 - c >= 2: q3 lies in a bisection band (few candidates), each checked individually.
usage: python3 -I pp2.py EMAX"""
import sys, numpy as np, pickle
from math import isqrt
EMAX=int(sys.argv[1])
def sig(p,e): return (p**(e+1)-1)//(p-1)
SL=300_000_000
sv=np.ones(SL+1,bool); sv[:2]=False
for i in range(2,isqrt(SL)+1):
    if sv[i]: sv[i*i::i]=False
PR=np.flatnonzero(sv); PR=PR[PR>11]
P=[int(x) for x in PR[PR<2_000_000]]
def abund_max(c,S0,H0,lo):        # largest q>=lo with sig(q,c)*S0 > 2*H0*q^c, or lo-1
    f=lambda q: sig(q,c)*S0>2*H0*q**c
    if not f(lo): return lo-1
    hi=2*lo
    while f(hi): hi*=2
    a,b=lo,hi
    while b-a>1:
        m=(a+b)//2
        if f(m): a=m
        else: b=m
    return a
def lin_lo(S0,H0):   # smallest integer x with S0*(x+1) < 2*H0*x  (needs 2H0>S0); None if impossible
    den=2*H0-S0
    if den<=0: return None
    return S0//den+1
c1_cases=[]; band_cases=[]; past=0; total_c1=0
for q1 in P:
    if q1>1200: break
    for a in range(1,EMAX+1):
        H1=1155*q1**a; S1=2304*sig(q1,a)
        if S1>=2*H1: continue
        T1=2*H1/S1; q2cap=int(1/(T1**0.5-1))+3
        for q2 in P:
            if q2<=q1: continue
            if q2>q2cap: break
            for b in range(1,EMAX+1):
                H2=H1*q2**b; S2=S1*sig(q2,b)
                if S2>=2*H2: continue
                d2=2*H2-S2
                # N/q2 and N/q1 prefixes (without q3)
                Hb=H1*q2**(b-1); Sb=S1*sig(q2,b-1)
                Ha=1155*q1**(a-1)*q2**b; Sa=2304*sig(q1,a-1)*sig(q2,b)
                for c in range(1,EMAX+1):
                    if (a,b,c)==(1,1,1): continue
                    hi=abund_max(c,S2,H2,q2+1)
                    if hi<=q2: continue
                    if c==1:
                        l1=lin_lo(Sb,Hb); l2=lin_lo(Sa,Ha)
                        if l1 is None or l2 is None: continue
                        lo=max(q2+1,l1,l2)
                        if lo>hi: continue
                        if hi>SL: past+=1
                        i0=np.searchsorted(PR,lo); i1=np.searchsorted(PR,hi,side="right")
                        n=i1-i0
                        if n: total_c1+=n; c1_cases.append((q1,a,q2,b,int(i0),int(i1)))
                    else:
                        lo=abund_max(c-1,S2,H2,q2+1)+1
                        for q3 in PR[np.searchsorted(PR,lo):np.searchsorted(PR,hi,side="right")]:
                            q3=int(q3); N=H2*q3**c; S=S2*sig(q3,c)
                            if S<=2*N: continue
                            if all(Sx*sig(p,e-1)<2*Hx*p**(e-1) for p,e,Hx,Sx in
                                   ((q1,a,1155*q2**b*q3**c,2304*sig(q2,b)*sig(q3,c)),(q2,b,1155*q1**a*q3**c,2304*sig(q1,a)*sig(q3,c)))):
                                band_cases.append((q1,a,q2,b,q3,c))
print("EMAX",EMAX)
print("c=1 prime-power cases:",total_c1,"in",len(c1_cases),"(q1,a,q2,b) groups; ranges past sieve:",past)
from collections import Counter
print("c=1 groups by (a,b):",Counter((a,b) for q1,a,q2,b,i0,i1 in c1_cases))
print("c>=2 cases:",len(band_cases),Counter((a,b,c) for q1,a,q2,b,q3,c in band_cases))
pickle.dump((c1_cases,band_cases),open("pp2_%d.pkl"%EMAX,"wb"))

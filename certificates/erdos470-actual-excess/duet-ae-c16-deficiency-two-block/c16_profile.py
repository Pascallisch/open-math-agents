# AE-C16 targeted search for near-extremal pairs: odd strictly primitive abundant N = R * p^a * q^b
# (p < q primes not dividing R), R an odd deficient number of small deficiency d.  For each R, every
# (p, a, q, b) allowed by the proved C12/C16 inequalities is tested exactly:
#   p < 4R/d (smaller prime); if kappa_p > 0: P < sigma(R), q < 2RP;  if kappa_p < 0: q - 1 < p sigma(R)/k;
#   Q^2 < 2qN and P^2 < 2pN (C9).
# Strict primitivity: N abundant and N/r deficient for every prime r | N.  Reports min log R / log N.
import sys, math
from sympy import factorint, primerange, isprime
RMAX=int(sys.argv[1]); DMAX=int(sys.argv[2])
def sig_f(f):
    s=1
    for r,e in f.items(): s*=(r**(e+1)-1)//(r-1)
    return s
best=[]; ntest=0; nfound=0
for R in range(3,RMAX+1,2):
    fR=factorint(R); sR=sig_f(fR); d=2*R-sR
    if d<1 or d>DMAX: continue
    for p in primerange(3, 4*R//d+1):
        if R%p==0: continue
        kap=2*R-p*d
        a=1
        while True:
            P=p**a
            if kap>0 and P>=sR: break
            if a>60: break
            # q range
            if kap>0: qmax=2*R*P
            else: qmax=p*sR//(-kap)+1
            if (sR*(p*P-1))*(qmax)<=2*R*P*(p-1)*(qmax-1): pass
            # abundance needs I(R)I(P)q/(q-1) > 2  ->  q-1 < sR*sig(P) / (2RP - sR*sig(P))
            sP=(p*P-1)//(p-1); den=2*R*P-sR*sP
            if den<=0: break   # RP not deficient, and larger a only raises I(RP)
            qlim=min(qmax, sR*sP//den+1)
            for q in primerange(p+1, qlim+1):
                if R%q==0: continue
                b=1
                while True:
                    Q=q**b; N=R*P*Q
                    if Q*Q>=2*q*N: break
                    f=dict(fR); f[p]=a; f[q]=b; s=sig_f(f); ntest+=1
                    if s>2*N:
                        ok=True
                        for r in f:
                            g=dict(f); g[r]-=1
                            if g[r]==0: del g[r]
                            if sig_f(g)>=2*(N//r): ok=False; break
                        if ok:
                            nfound+=1; t=math.log(R)/math.log(N)
                            best.append((round(t,4),N,R,d,(p,a),(q,b),'kappa',kap,'E',s-2*N))
                    b+=1
            if P*p*P>=2*p*R*P*qlim*qlim: break
            a+=1
best.sort()
print('R<=',RMAX,'d<=',DMAX,'tested',ntest,'strictly primitive found',nfound)
for x in best[:25]: print(x)

"""Planted controls for boxk: every brute-force small-d toy solution (same family as ctlK) must lie in a LIVE box,
with Rlo<=R<=Rhi, k<kap1 and k'<kap2.  broken=True drops '-d' in the m-bound and must still pass (weaker) — so we also
run a 'wrong' variant (Rlo := floor(rho)+2) which must FAIL on some solution, showing the controls bite."""
import sys; sys.path.insert(0,'.')
from boxk import *
from sympy import divisor_sigma, primerange
def run(wrong=False):
    n=ok=0; bad=[]
    for A in range(1,4001,2):
        s=int(divisor_sigma(A)); D=2*A-s
        if D<=0: continue
        ps=[q for q in primerange(3,400) if A%q]
        for p in ps:
          if D*p<=2*A: continue
          for r in ps:
            if r<=p: continue
            for a in range(2,5):
              for c in range(2,5):
                d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
                if not (0<d<min(E(D,s,p,a),E(D,s,r,c))): continue
                n+=1; L=lambda q: D*q-2*A
                # single box [p,p] (finest box) and the dyadic box containing p
                good=True
                for (K,lo,hi) in [(0,p,p)]+[(K,lo,hi) for (K,lo,hi) in boxes_gen(A,s,D,p,10**6) if lo<=p<=hi][:1]:
                    lo=max(lo,min(x for x in ps if D*x>2*A)) if False else lo
                    bx=box_one(A,s,D,a,c,d,K,max(lo,(2*A)//D+1),hi)
                    if len(bx)<7: good=False; break
                    _,lo,hi,Rlo,Rhi,k1,k2=bx
                    if wrong: Rlo+=1
                    k=p*s-L(p)*(r-1); k2v=r*s-L(r)*(p-1)
                    if not (Rlo<=r<=Rhi and 0<k<k1 and (2*A*s-D*k)%L(p)==0 and 0<k2v<k2 and (2*A*s-D*k2v)%L(r)==0): good=False; break
                ok+=good
                if not good: bad.append((A,p,a,r,c,d))
    return n,ok,bad[:3]
print('sound variant:',run(False))
print('wrong variant (must fail some):',run(True))

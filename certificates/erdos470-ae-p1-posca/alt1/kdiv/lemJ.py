"""Lemma J (per-box Lemma T + exact j-scan + direct scan).  Variables: P = the 'driving' prime (exp a), Q = the other (exp c).
 Role 1: P=q (es), Q=R (eb).  Role 2: P=R (eb), Q=q (es).  In both roles (Lemma R/S, d = deficiency):
   Q = ceil(ρ_a(P)),  ρ_a(P) = sσ(P^a)/E_a(P)  (decreasing in P),
   E_a(P)·j = 2As·σ(Q^{c-1}) - d·L(P),  j = k σ(Q^{c-1}) - L(P) integer >= 1.
 (T) box with P in [Plo,Phi], Q <= Qhi:  J := floor((2As σ(Qhi^{c-1}) - d L(Plo)) / E_a(Plo)) < 1  =>  no solution.
 (j-scan) for each j in [1,J]: h_j(P) = (j E_a(P) + d L(P))/(2As) = σ(Q^{c-1}) with Q in [ρ, ρ+1):
   P in [P_a(j), P_b(j)),  P_a = min{P: h_j(P) >= σr(ρ(P))},  P_b = min{P: h_j(P) >= σr(ρ(P)+1)},  σr(x) = Σ_{i<c} x^i
   (h_j increasing, σr∘ρ decreasing => monotone predicates; exact Fractions, integer binary search).
 (direct) every integer P in range (primes only, gmpy2 is_prime never rejects a prime): Q = ceil(ρ(P)), test exactly.
 Every candidate is tested exactly: 2A q^es R^eb - s σ(q^es) σ(R^eb) == d with q<R."""
from fractions import Fraction as Fr
import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from alt1 import S,E
from gmpy2 import is_prime
def cdiv(a,b): return -(-a//b)
def rho(s,D,P,a): return Fr(s*S(P,a),E(D,s,P,a))
def sr(x,c): return sum(x**i for i in range(c))
def Jbound(A,s,D,a,c,d,Plo,Qhi):
    return (2*A*s*S(Qhi,c-1)-d*(D*Plo-2*A))//E(D,s,Plo,a)
def test(A,s,D,es,eb,d,q,R): return q<R and 2*A*q**es*R**eb-s*S(q,es)*S(R,eb)==d
def jscan(A,s,D,a,c,d,Plo,Phi,J,role,es,eb,jlo=1,cap=None):
    """two-phase: intervals first; if cap and total length > cap: return None, total."""
    hits=[]; ncand=0; M=2*A*s; ivs=[]; tot=0
    for j in range(jlo,J+1):
        def first(pred):
            lo,hi=Plo,Phi+1
            while lo<hi:
                mid=(lo+hi)//2
                if pred(mid): hi=mid
                else: lo=mid+1
            return lo
        def ge(P,shift):   # h_j(P) >= sr(ρ(P)+shift)  with ρ = T/E, exact integers: (jE+dL) E^{c-1} >= M Σ (T+shift E)^i E^{c-1-i}
            Ep=E(D,s,P,a); T=s*S(P,a)+shift*Ep
            return (j*Ep+d*(D*P-2*A))*Ep**(c-1) >= M*sum(T**i*Ep**(c-1-i) for i in range(c))
        Pa=first(lambda P: ge(P,0))
        Pb=first(lambda P: ge(P,1))
        if Pb>Pa: ivs.append((Pa,Pb)); tot+=Pb-Pa
        if cap is not None and tot>cap: return None, tot
    for Pa,Pb in ivs:
        for P in range(Pa,Pb):
            ncand+=1; r=rho(s,D,P,a); Q=cdiv(r.numerator,r.denominator)
            q,R=(P,Q) if role==1 else (Q,P)
            if test(A,s,D,es,eb,d,q,R): hits.append((q,R))
    return hits,ncand
def direct(A,s,D,es,eb,d,lo,hi,primes_only=True):
    hits=[]; n=0
    for q in range(lo,hi+1):
        if primes_only and not is_prime(q): continue
        n+=1; Eq=E(D,s,q,es)
        if Eq<=0: continue
        R=cdiv(s*S(q,es),Eq)
        if test(A,s,D,es,eb,d,q,R): hits.append((q,R))
    return hits,n

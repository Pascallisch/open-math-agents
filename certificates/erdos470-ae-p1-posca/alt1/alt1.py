"""ALT1: P = A * p^a * r^c (a,c>=2), sigma(P) = 2P - d (d=6 physical).  A=H_b, s=sigma(A), D=2A-s.
Identity (I):  E_a(p) E_c(r) = d*D + 2A s S_{a-1}(p) S_{c-1}(r),  E_k(q)=D q^k - s S_{k-1}(q), S_k(q)=sigma(q^k).
For fixed (p,a): with al=D*E_a(p), be=s*E_a(p)+2As*S_{a-1}(p), the equation in r is
   f_c(r) = al*r^c - be*S_{c-1}(r) - d*D = 0,  and f_c(r)/r^c = al - be*sum_{j=1..c} r^-j - dD r^-c is strictly
   increasing for r>1 => at most one root; integer bisection keeping f(lo)<=0<f(hi) is complete.
c-cutoff: L(n)=al - be/(n-1).  r_inf = 1 + be/al.  For n0=floor(r_inf) (and n0+1), f_c(n)/n^c = L(n) + n^-c (be/(n-1) - dD);
   once n^-c|be/(n-1)-dD| < |L(n)| for n=n0,n0+1 (excluding n with L(n)=0, where f(n)/n^c = n^-c(al-dD) != 0),
   the signs at n0, n0+1 are fixed for all larger c, so the unique root lies strictly inside (n0, n0+1) or the
   integer root is excluded => no integer root for any larger c.
Ordering: min(p,r) < 2s/D + 2 (proof in README).  Enumerate the smaller prime p in (s/D, 2s/D+2) with exponent a,
   and all c>=2 for the other prime (either can be larger in exponent)."""
import sys, json, time
from fractions import Fraction as Fr
from gmpy2 import mpz, is_prime, next_prime
def S(q,k): return (q**(k+1)-1)//(q-1) if k>=0 else 0
def E(D,s,q,k): return D*q**k - s*S(q,k-1)
def roots_c(A,s,D,p,a,d=6,cmax=10**4):
    Ea=E(D,s,p,a)
    if Ea<=0: return [],0,'Ea<=0'
    al=D*Ea; be=s*Ea+2*A*s*S(p,a-1); dD=d*D
    rinf=Fr(int(al+be),int(al)); n0=rinf.numerator//rinf.denominator
    hits=[]; c=2
    while c<=cmax:
        f=lambda r: al*r**c - be*S(r,c-1) - dD
        lo=mpz(2)
        if f(lo)<=0:
            hi=max(mpz(4),mpz(n0)+2)
            while f(hi)<=0: hi*=2
            while hi-lo>1:
                m=(lo+hi)//2
                if f(m)<=0: lo=m
                else: hi=m
            if f(lo)==0: hits.append(dict(p=int(p),a=a,r=int(lo),c=c,r_prime=bool(is_prime(lo)),distinct=bool(lo!=p)))
        # cutoff test
        ok=True
        for n in (n0-1,n0,n0+1):
            if n<2: continue
            L=Fr(int(al))-Fr(int(be),int(n-1))
            tail=abs(Fr(int(be),int(n-1))-int(dD))/Fr(int(n)**c)
            if L==0:
                if al==dD: ok=False
            elif not tail<abs(L): ok=False
        if ok: return hits,c,'cut'
        c+=1
    return hits,c,'cmax'
def toy_search(Amax=400,Pmax=60,kmax=4,d=6):
    from sympy import divisor_sigma, primerange
    out=[]
    for A in range(1,Amax+1,2):
        s=int(divisor_sigma(A)); D=2*A-s
        if D<=0: continue
        ps=[q for q in primerange(3,Pmax) if A%q]
        for i,p in enumerate(ps):
            for r in ps:
                if r==p: continue
                for a in range(2,kmax+1):
                    for c in range(2,kmax+1):
                        if 2*A*p**a*r**c - s*S(p,a)*S(r,c)==d: out.append((A,p,a,r,c))
    return out

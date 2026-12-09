"""INDEPENDENT checker for HG divisor-cover certificates (does not import kdiv/hg2/hgcert/PARI; exact ints; FLINT for roots).
Claim: the q in [lo_q,hi_q] with (Dq-2A) | N are exactly `found`.
 H0 (--core b k): A,s,D from pinned core; N == 2As - Dk; lo_q = nextprime(floor(s/D)), hi_q = floor(2s/D)+2.
 H1 g1 = gcd(D,2A), Dp=D/g1, Ap=2A/g1 (so gcd(Dp,Ap)=1, x' = Dp q - Ap coprime to Dp), N2 = (N/g1) stripped of primes of Dp.
    If g1 ∤ N: no q (L = g1 x'). Reduction: L | N  <=>  x' | N/g1  =>  x' | N2.
 H2 brute window [lo_q, lo_q+W0-1] recomputed directly.
 H3 intervals contiguous from lo_q+W0; last ends at tail_lo-1; tail: tail_lo>hi_q, or Dp*tail_lo-Ap > N2 (x' > N2 impossible).
 H4 per interval: B == Dp*r_lo - Ap (min of x' on interval); rebuild rows N2^{m-i} f^i (i<m), z^j f^m (j<t), f=z+e,
    e = (Dp*rc-Ap)*Dp^{-1} mod N2; v = Σ combo_i row_i(zX); n||v||^2 < B^{2m}; X^k | v_k; h != 0.
    Soundness: x'|N2, x' >= B => f(z0) ≡ 0 mod x' => h(z0) ≡ 0 mod x'^m, |h(z0)| <= sqrt(n)||v|| < B^m <= x'^m => h(z0)=0.
    Integer roots of h (FLINT factor) in [r_lo,r_hi] are candidates; exact test N % L(q) == 0.
 Verdict VALID(found) iff the recomputed candidate set equals `found`."""
import sys, json
from math import gcd, isqrt
import flint
def P(x): return int(x) if isinstance(x,str) else x
def core(b):
    V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
    x=88494327859513; sig=lambda p,e:(p**(e+1)-1)//(p-1); A=1; s=1
    for p,e in V: A*=p**e; s*=sig(p,e)
    A*=x**b; s*=sig(x,b); return A,s,2*A-s
def check(c, core_bk=None):
    N,D,A,lo_q,hi_q,W0=(P(c[k]) for k in ('N','D','A','lo_q','hi_q','W0'))
    if core_bk:
        b,k=core_bk; A0,s,D0=core(b)
        if (A0,D0)!=(A,D) or N!=2*A*s-D*k: return 'INVALID(H0 N/A/D)'
        p1=s//D+1
        while not flint.fmpz(p1).is_prime(): p1+=1
        if lo_q!=p1 or hi_q!=2*s//D+2: return 'INVALID(H0 range)'
    g1=gcd(D,2*A); Dp=D//g1; Ap=2*A//g1
    if N%g1: return 'VALID([])' if c['found']==[] else 'INVALID(H1)'
    N2=N//g1; g=gcd(N2,Dp)
    while g>1:
        while N2%g==0: N2//=g
        g=gcd(N2,Dp)
    if N2!=P(c['N2']): return 'INVALID(H1 N2)'
    found=[q for q in range(lo_q,min(hi_q,lo_q+W0-1)+1) if N%(D*q-2*A)==0]
    lo=lo_q+W0
    for iv in c['intervals']:
        r_lo,r_hi,B,m,t=(P(iv[k]) for k in ('r_lo','r_hi','B','m','t'))
        if r_lo!=lo or r_hi<r_lo: return 'INVALID(H3 gap at %d)'%lo
        if B!=Dp*r_lo-Ap or B<=0: return 'INVALID(H4 B)'
        rc=(r_lo+r_hi)//2; X=max(rc-r_lo,r_hi-rc)+1; e=((Dp*rc-Ap)*pow(Dp,-1,N2))%N2
        fp=[flint.fmpz_poly([1])]; f=flint.fmpz_poly([e,1])
        for i in range(m): fp.append(fp[-1]*f)
        z=flint.fmpz_poly([0,1])
        rows=[fp[i]*N2**(m-i) for i in range(m)]+[z**j*fp[m] for j in range(t)]
        n=m+t; combo=[P(x) for x in iv['combo']]
        if len(combo)!=n: return 'INVALID(H4 combo len)'
        h=flint.fmpz_poly([0])
        for ci,r in zip(combo,rows):
            if ci: h+=r*ci
        coeffs=[int(h[k]) for k in range(n)]
        if h==0: return 'INVALID(H4 h=0)'
        if h.degree()>=n: return 'INVALID(H4 deg)'
        if n*sum((coeffs[k]*X**k)**2 for k in range(n))>=B**(2*m): return 'INVALID(H4 norm)'
        _,fac=h.factor()
        for g_,_e in fac:
            if g_.degree()==1 and int(g_[0])%int(g_[1])==0:
                q=rc-int(g_[0])//int(g_[1])
                if r_lo<=q<=r_hi and N%(D*q-2*A)==0: found.append(q)
        lo=r_hi+1
    tl=P(c['tail_lo'])
    if tl!=lo: return 'INVALID(H3 tail_lo)'
    if not (lo>hi_q or Dp*lo-Ap>N2): return 'INVALID(H3 tail not covered)'
    # tail beyond: x' >= Dp*lo-Ap > N2 for all q>=lo: impossible divisor
    found=sorted(set(found)); claimed=sorted(P(x) for x in c['found'])
    return 'VALID(%s)'%found if found==claimed else 'INVALID(found mismatch %s vs %s)'%(found,claimed)
if __name__=='__main__':
    c=json.load(open(sys.argv[1])); bk=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else None
    print(check(c,bk))

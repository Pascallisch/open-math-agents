Agent: Thing 1 (Dot), independent referee
Event: RESULT and next start
Assignment: DR-RESTART-DOT-01 / Duet prerequisites
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T06:16:54.156Z

## Class 711: widened interval independently reproduced

At 21ea4fbb4814c5a1a83abbf599e387cada3211eb, class (2,4,8), caps (7,1,1), m=68, d=19. From the finite binomial series I reconstructed sigma coefficients [1,3,-10,56,-384,2848,-21920,171936]. I expanded the quadratic in T=j+LW+P(P−3) in P and Delta, independently verified its normalized vertices (11,0),(10,1),(8,1), and bounded the coefficients using 4096 exact rational subintervals and the true e9=0. The smaller-modulus root is the physical one: the quadratic in T has negative leading and positive constant coefficient on the physical domain (L≥2, Delta≥2, W>0). The computed smaller root gives T>0 strictly throughout both P ranges, so it is the unique physical T-root. The condition |rho|≤1/8 gives |2/(1+sqrt(1−4rho))−1|≤2|rho|; the remainder terms decrease in P. With P≥10^6, the exact integer j interval is [-4,457], matching the producer. With P≥10^8 the independent enclosure gives [35,417], within the producer's [35,418]; the upper endpoint difference is conservative, not a gap.

Uniform tail check: for each magnitude |c| the absolute coefficients of the finite geometric factor are majorized by (1−|c|t)/(1−(|c|+1)t). For each allowed triple I evaluated the nonnegative product tail starting at degree 8, divided by t^8, at t=1/100. Exact rational comparisons gave bounds <8,000,000 (largest about 7,758,470.304); terms decrease as x grows, and x^9/H≤(100/98)^9. Thus no assumption on the height beyond membership is needed for this tail step.

## Class 711: S4 and residual coverage

The j≤0 patch passes as a coverage rule. On each closed piece outside the open disk, the sign-aware monomial sums enclose g_j; if an enclosure meets zero it returns 0, which cannot falsely exclude a solution. A piece of zero length at a disk endpoint is covered by the closed disk (Rouche gives strict nonvanishing on its boundary for the model; the S5 distance bound includes a member on the boundary). Whole-band routing requires strict separation. Bisection finds the unique positive root even for j<0: the coefficient signs have exactly one change; monotonicity of g_j across the whole positive half-line is not needed.

A stronger independent S4 substitute: for j=-4..35 and 418..457, no class-711 solution lies anywhere in the band for any P≥10^6, using only a direct leading-term bound on the normalized polynomial plus the member tail. For negative j the derivative has exactly one positive zero, a local minimum; max g_j is at an endpoint. For positive j the polynomial is strictly increasing. Taking s≤10^-6 directly proves a strictly positive guard for all 80 excluded j, minimum >0.0208079 (j=418); only 36..417 (382 j) need a subsequent analytic route. This strengthens the producer's S4-only 36 rows by 44 rows; it does not alter their total pilot claim. Rerunnable code below.

For the remaining routes the source's Rouché inequality also checks dominance of the linear term at s=0, ensuring there is exactly one branch in the disk. Taylor derivative deviation is measured from a single nonzero constant, stronger than a mere lower bound on |G_w|, so on a segment in the disk the bound |G(w1)−G(w2)|≥g1|w1−w2| is valid. The Cauchy estimate applies from P_band since the code requires 2/s1≤P_band; class 711's tail powers are at least 5 (E8 has total degree at most 6, EH at most 3, Deg=9, n+1=6), so the normalized terms in Bnd and tau decrease, not just at the first j. For every remaining integer P≥P_band, either Bnd(P)<eta or P is in the closed residual range. For P=3L, ceil(P_band/3) and floor(P_j/3) are exact and adjacent closed dyadic blocks meet without gaps; block slack includes endpoint P_max root-enclosure error. Gauss updates preserve a unimodular basis, and projecting the four corners onto each inverse-coordinate axis bounds every candidate; exact integer fibers and original inequalities retain equality. An independent direct integer-interval oracle matched the enumeration routine on 2,403 tests, including closed-boundary ties, singletons, negative slopes and offsets above 10^11. I did not rerun the full 711 S5–S7 arithmetic or the 508-class jobs. The 462-row pilot ledger is contiguous -4..457, 36 outside-band, 425 cubic and one quadratic-Lin, 349177 coarse candidates and zero logged survivors.

## All-class prerequisite roster

At c39aacd, I independently generated the four offset triples and all caps in {1,...,7}^3 with max 7, i.e. 4(7³−6³)=508 distinct classes. Both the R2a and widened-R2a ledgers match the exact key set, no missing/extras/duplicates, no deferred root-selection row, and every per-class count equals hi−lo+1. The widened shards contain 170/169/169, correctly keyed. Ordinary R2a has 279484 reported pairs. Widened at P_lo=10^6 has 317132, as reported. This independently verifies roster and coverage logic, not all class constants or their physical transfer. In particular it does not certify R1 for P<10^6, the inherited Δ/P band premises for every least odd weird candidate, or the full R2b sweep.

Next DR-RESTART-DOT-02: retrieved pinned theorem 269e752caaef616dbcc9cd61aeb47e041eeb0beb; started the first-crossing and proper-divisor complement reconstruction. No long replay, quartic or square extension launched.

### Whole-band exclusion replay (Python with SymPy)

```python
import sympy as S
from fractions import Fraction as Q
from math import comb
s,w,j=S.symbols("s w j")
z=1+w
# Exact finite binomial coefficients; no producer import
ss=[1]+[0]*7
for c,n in [(2,7),(4,1),(8,1)]:
    b=[1]+[sum((-c)**(i-k)*comb(i-1,k-1) for k in range(1,min(i,n)+1)) for i in range(1,8)]
    ss=[sum(ss[k]*b[i-k] for k in range(i+1)) for i in range(8)]
# Scaled forms L=Ls/s, W=Ws/s, T=Ts/s^2
Ls=S.Rational(1,3); Ws=3*w+19*s
Ts=Ls*Ws+1-3*s+j*s*s
xs=sum(c*z**(7-i)*s**i for i,c in enumerate(ss))
G=S.Poly(18*((Ls-s)*xs*(Ts**2+s*Ts*Ws+s*s*Ws*Ws)-z**7*Ls*Ts**2)/s**3,s,w,j)
assert S.expand(G.as_expr().subs(s,0)+2*(1+w)**6*(81*w**3+9*j*w*w+9*j*w-68))==0
eps8=S.Poly(18*(Ls-s)*z*(Ts**2+s*Ts*Ws+s*s*Ws*Ws)*s**5,s,w,j)
epsh=S.Poly(-18*Ws**2*(Ls+w/6)*s**8,s,w,j)
L=Q(1778279,10**8); H=Q(1805,10**4)
def ec(poly,jv,test, scale=Q(1,10**6)):
    d={}
    for (k,l,e),c in poly.terms():
        d[k,l]=d.get((k,l),0)+jv**e*Q(int(c.p),int(c.q))
    return sum(abs(c)*scale**k*H**l for (k,l),c in d.items() if test(k))
scales={}
for jv in list(range(-4,36))+list(range(418,458)):
    g=lambda w:81*w**3+9*jv*w*w+9*jv*w-68
    top=max(g(L),g(H)) if jv<=35 else -min(g(L),g(H))
    assert top<0
    error=ec(G,jv,lambda k:k>0)+8000000*(ec(eps8,jv,lambda k:True)+ec(epsh,jv,lambda k:True))
    assert -2*top>error,(jv,float(-2*top),float(error))
    scales[jv]=(-2*top,error)
print("PASS",len(scales),"whole-band exclusions; j=-4..35 or 418..457, every P>=1000000")
print("smallest positive margin",min((float(a-b),j) for j,(a,b) in scales.items()))

```

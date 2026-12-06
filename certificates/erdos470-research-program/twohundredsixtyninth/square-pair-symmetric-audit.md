# Audit: symmetric square–square blocks

Let N=Ap²q² be odd abundant, 3≤p<q fresh, with d=2A−σ(A)>0 and E>0. Put S=σ(A), s=p+q, t=pq, C=s²+s+1, B=t(s−1)+C. Direct expansion of σ(p²)σ(q²)=t²+B gives

    SB=dt²+E.

Set K=dt−S(s−1), so Kt=SC−E. Then

    m=ds−K=[d(sC−t(2s+1))+E(s−1)]/B>0,

because t≤s²/4. Eliminating t yields the exact identity

    S[(2d+m)s+d−m]=(ds−m)²+dE.

The positive integer L=(2d+m)s+d−m divides

    R=(m²+dm+d²)²+dE(2d+m)²>0,

as follows by multiplying the right side of the preceding identity by (2d+m)² and substituting (2d+m)s=m−d modulo L. Since L≥(d+m)s/2, this gives the absolute estimate

    s≪(d+m)³+dE(d+m).

If E≤p², then B≥t(s−1) gives m≪d s²/t+E/t≪d q/p. Thus either q≫p^(3/2)/d^(3/2), or p≪d²E. Also B≪ts, so S≥dt²/B≫dt/s≫dp, and A>S/2≫dp. In the first branch N=Ap²q²≫dp³q²≫p⁶/d²; in the second p²≪d⁴E². If E>p², the second upper bound is automatic for positive integer d,E. Therefore

    T=p² ≪ max(d^(2/3)N^(1/3), d⁴E²)

with absolute constants. For fixed d,E, the second branch eventually disappears and q≫p^(3/2), T=O(N^(1/3)). In particular, bounded d,E cannot realize the near-balanced N^(2/5) square–square regime of the pair analysis. The statement assumes a deficient A and does not bound d or eliminate all odd abundant numbers.

## Fixed-parameter comparison across heights

For fixed d,E, the pair-height and resultant bounds combine with the square–square estimate to give T=O_{d,E}(N^(3/8)) for all block heights. Here T=min(p^a,q^b). The b=1 branch is controlled by R268, and a=b=2 by the symmetric estimate above. If the smaller base is a singleton, p<4A/d and N≥AT² imply T≪_d N^(1/3).

For the remaining b≥2 and T>2E, both A and H=Ap^a must be deficient, and h=dp−2A is nonzero. If h<0, then p^a<σ(A)<2A, giving T³<2N. If h>0, saturation gives dp/4<A<dp/2. The weighted R267 inequality has E/T≤1/2, so at least one of Aq/p^a and Ap/q^b exceeds 1/15.

When a≥3, the first alternative gives q≥p^a/(15A) and

    N≥(p^a)³/(225A) ≫ (p^a)^(3−1/a)/d.

The second gives q^b≤15Ap and N≫(q^b)³/d. Both imply T≪_d N^(3/8). When a=2,b≥3, the first alternative using q^b≥q³ gives N≫(p²)³/d². In the second, q^b≤15Ap≤(15/2)dp² while q^b>p³, so p and then all remaining quantities are bounded in terms of d. Thus the weakest surviving fixed-d exponent lies in the (a,b)=(3,2) orientation; this identifies a necessary near-extremal regime, not an example attaining it.

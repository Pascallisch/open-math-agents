# Actual-excess separator transfer: scope and obstruction

7 December 2026. This independently checks the director's arbitrary-E transfer at the end of `existence/e942-20261207/complement-size.md` and combines it with primitive deletion and the actual first-width factorization. The original fixed-prefix separator criterion is the director's and Team Existence's; the consequences below are conditional deductions, not a claimed resolution of Erdős 470(i). No finite scan was used. Independent review remains outstanding.

Let N=KHp^a be a least odd weird integer, with K,H,p^a pairwise coprime, K>1 and actual E=σ(N)−2N>0. Put

    g=gcd(2K,σ(K)), B=σ(K)/g, C=2K/g,
    c=E/g, d=C−B>0, X=C/B, λ=E/σ(K)=c/B.

The proper divisor K is deficient and K>1, so 1<X<2; g|E and gcd(B,C)=gcd(B,d)=1. The director's transfer is correct: if H≤L and rational separators v₁,v₂ exist at D=L and D=LP respectively, with P=4v₁L, then

    M=Hp^a < T=2v₂L(2L+λP),                                  (1)
    ρ=least residue of −cC⁻¹ mod B satisfies ρ<T.               (2)

The signed gap at the second comparison is

    σ(H)/H · p/(p−1) − X
      =[σ(H)+λ(p−1)]/[H(p−1)p^a].                             (3)

At the first comparison, KH being a proper divisor implies σ(H)/H<X. The initial determinant separation gives p−1<P. At the second, cancellation of the denominator H(p−1) in (3) gives p^a<2v₂[σ(H)+λ(p−1)]; multiplication by H and H≤L, σ(H)/H<X<2 give (1). The residue comes from Bσ(M)=CM+c. This derivation uses the same E, not a freely chosen auxiliary shift.

## Exact separator feasibility and a reduced-deficiency barrier

At any positive integer D, a rational separator exists exactly when B>2D. For sufficiency use the exact reduced fraction (C,B), whose denominator is then >2D. For necessity, if a separator u/v differs from C/B, the nonzero integer |Cv−Bu| is at least 1, and the strict closeness requirement forces B>2D; if it equals C/B, reducedness gives v=B>2D. Thus the two tests require B>2L and B>2LP, and the actual choice of v₁ controls feasibility and strength.

A much stronger structural restriction follows from X=1+d/B. Because u₁/v₁ is reduced and v₁>2L≥2, u₁−v₁ cannot be zero. Closeness at D=L gives

    v₁d/B > 1−1/(2L),    P>(4L−2)B/d.                          (4)

A second separator requires v₂>2LP and hence B>2LP. Therefore the certificate is unavailable unless

    d>8L²−4L.                                                   (5)

Even if both separators exist, (2) can exclude a proposed H≤L only if T≤ρ<B. Inserting (4), v₂>2LP and λ=c/B yields

    T/B > (32L⁴−16L³)/d + 4cL²(4L−2)²/d².                    (6)

Consequently a necessary condition for this particular certificate to have any exclusionary force is

    d²>(32L⁴−16L³)d+4cL²(4L−2)².                            (7)

At the smallest explicit excess E=2, g|2. For L=1, (7) requires d≥18 when g=1 (c=2) and d≥17 when g=2 (c=1). If K is an odd square, σ(K) is odd, hence g=1 and d is odd; this strengthens the first threshold to d≥19. These are limitations on the separator test, not necessary conditions for the existence of a weird integer. If B=1 or ρ is zero/small the residue comparison has no force. A particular residue may fail to violate (2) even when all inequalities above allow it.

Primitive deletion also supplies the exact same-E constraint

    E<σ(K)σ(H),   λ<σ(H)<2H≤2L.                               (8)

The first inequality comes from the proper divisor N/p, and the second from deficient KH. It does not remove the λP term from (1): it only yields σ(H)+λ(p−1)<pσ(H), retaining the factor p. An earlier interim claim of a universal 6v₂L² bound omitted this p and is withdrawn.

## Exact incompatibility with a normalized deficient core

If K is the normalized core of the actual-excess program, D₀=2K−σ(K) divides K. Writing K=D₀A and σ(K)=D₀S with S=2A−1 gives

    g=gcd(2K,σ(K))=D₀,   B=S,   C=S+1,   d=1.

Therefore (5) fails for every L≥1: **neither separator choice nor varying K can make this two-separator certificate applicable to that exact normalized core.** For odd K and E=2, D₀|E and D₀ is odd, so D₀=1; the same no-certificate conclusion holds. This is not a nonexistence theorem for an odd almost-perfect K, a least odd weird N, or the actual E=2 case.

At first width the elementary size observation agrees: if one exterior singleton is marked and K is kept as the normalized core, the other two form H∼9S², so B=S≤2H and even the first separator is unavailable. The reduced-deficiency argument is stronger and holds without this asymptotic or any rank bound.

## Folding the other exteriors into K: the singleton obstruction

Let H=1 and a=1 instead, so the marked block is an exterior singleton and K=N/p. This factorization is allowed and keeps the same N,E; deletion gives λ<1. The exact equation gives

    X−1=(1−λ)/p<1/p,       ρ≡p (mod B),    0≤ρ≤p.

For any L≥1, a first separator forces v₁(X−1)>1−1/(2L)≥1/2, hence v₁>p/2. Therefore P>2pL and v₂>2LP>4pL². The bound in (1) satisfies T>4v₂L²>16pL⁴>p≥ρ. Thus the residue comparison is vacuous for this singleton split, irrespective of E or core rank. In particular, combining the two alternatives shows why neither the original normalized core with a two-prime H nor the folded-core singleton split closes the actual first-width case. Other decompositions and higher prime powers are not ruled out by this argument.

These conclusions preserve the director's exact transfer and identify the point at which its fixed-prefix strength fails uniformly across varying normalized cores. They do not prohibit some other separator method, a different unitary split, or additional physical-divisor constraints from having force.

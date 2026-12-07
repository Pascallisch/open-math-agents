# Rank-adaptive determinant bound at the actual excess

7 December 2026. This note independently reconstructs the saturated-index determinant and combines it with the exact one-occurrence deletion inequality. The determinant/Dickson mechanism and deletion identity are prior classical/project inputs; the reciprocal-mass presentation below is a derived consequence, not a claim of priority for those inputs. Independent review is outstanding.

Let N=K∏_{i=1}^r p_i^{a_i} be strictly primitive abundant, with r≥1, gcd(K,∏p_i)=1 and K deficient. This includes any least odd weird N and any proper unitary choice of K. The exponents are positive and N may have even factors until the stated odd specialization. Set

    s=σ(K), P=∏p_i, F_i=σ(p_i^{a_i}), M=max_i F_i,
    B=K∏(p_i−1), C=sP, J=C−2B,
    x_i=p_i^{a_i}, z_i=1/(p_i x_i), R=∏(1−z_i), η=E/σ(N).

Here E=σ(N)−2N is the actual excess. The saturated index is λ=C/B and I(N)=λR>2. Hence J>0. Also the largest exterior prime divides C but not B: it divides neither K nor any p_i−1. Therefore J is nonzero already at the rational level, with no assumption on the other prime factors of K. In particular J≥g=gcd(C,B), so C/J≤C/g, the reduced numerator of λ.

For every i, N/p_i is deficient, and the exact relation p_iσ(N/p_i)=σ(N)−σ(N)/F_i gives

    E < σ(N)/F_i = s∏_{j≠i}F_j;     η<1/M.                    (1)

This is a strict inequality because all proper divisors of a least weird number are deficient. (For a merely nondeficient-deletion hypothesis replace < by ≤ throughout.) The exact determinant identity is

    J/C = 1−(1−η)R = (1−R)+ηR
        < Σ_i 1/(p_i x_i)+1/M.                                (2)

The identity retains the same E throughout; the inequality only uses the union bound for the finite product and (1). In particular, with X=min_i x_i and Y=max_i x_i,

    X < (C/J)[X/Y+Σ_i 1/p_i].                                (3)

Indeed M≥Y. This variant can be much sharper when one actual block is much larger than the smallest.

Let q=min_i p_i. Since F_i≥p_i+1 and η<1/M, I(N)<2/(1−1/M)≤2(q+1)/q. Also log I(p_i^{a_i})≥log(1+1/p_i)≥1/(p_i+1)≥q/[(q+1)p_i]. Consequently

    Σ_i 1/p_i < (1+1/q) log[2(q+1)K/(q s)].                 (4)

No prime-density assumption, spacing bound or fixed rank enters (4). Combining (3)–(4) gives

    min_i p_i^{a_i}
      < (C/J){1+(1+1/q) log[2(q+1)K/(q s)]}.                (5)

For odd N, q≥3 and s≥K, so the bracket is ≤1+(4/3)log(8/3)<2.31. Strict deficiency of K can improve the logarithm substantially, especially when K is nearly perfect. At variable q it improves to 1+log(2K/s)+o(1). Equation (5) works at every actual exterior rank and allows sparse or repeated prime powers. It forces a comparatively short block in the given support, but its factor C/J can grow with that support: it does not bound the rank or solve the general odd weird problem.

For example, if q≤p_i≤Lq, all a_i≥r+1 and q≥3, then C≤s(Lq)^r and (5) forces q<2.31 s L^r. This excludes that whole height profile whenever q≥2.31 s L^r, even when r varies. The dependence L^r and s makes this a relative statement. In the first-width three-singleton route, X≈q whereas C/J is typically at least of support scale; (5) alone gives no contradiction and does not replace the existing signed-mean, physical-supplier or same-E nonrepresentation arguments. Choosing a smoother unitary prefix K can improve s and gcd(C,B), but removing or adding whole blocks changes the marked support; the exact N and E stay the same. No conclusion is asserted for a nonunitary K or an arbitrary smooth divisor.

There is also a rank cost for a fixed deficient core. The exact saturation λ>2 gives

    Σ_i 1/(p_i−1) > log(2K/s),   r > (q−1)log(2K/s).        (6)

The second inequality is a direct bound, not a claim that arbitrary prime subsequences are dense. It illustrates why an unbounded-rank tail can evade bounds depending only on a fixed K and its least exterior prime.

**Controls.** N=945=27·5·7 is genuinely strictly primitive abundant: σ(N)=1920, E=30, while σ(N/3)=576<630, σ(N/5)=320<378 and σ(N/7)=240<270. With K=27, (s,P,B,C,J)=(40,35,648,1400,104), M=8 and η=1/64<1/8; the exact identity (2) holds. It is semiperfect, so it controls the arithmetic rather than weirdness. The even weird 70, with K=5 and marked primes 2,7, also satisfies the general determinant/deletion identity; the odd-only numerical constant (5) is not invoked for q=2. The small [exact rational checker](check-rank-adaptive-deletion-terra.py) verifies both controls.

## Exact scale in the surviving first-width singleton regime

Under the earlier three-singleton first-width hypotheses, p_i∼3S, E=De with e=O(S), K=D(S+1)/2 and N=Kp₁p₂p₃. Thus η=E/σ(N)=O(S⁻³), whereas Σz_i=Σ1/p_i²=(1+o(1))/(3S²). The exact identity (2) consequently gives

    J/C=(1+o(1))/(3S²),    C/J=(3+o(1))S².

Here X=(3+o(1))S. Thus the rank-adaptive upper bound has a full factor of order S of slack on this actual-E family. Merely adding the exact primitive-deletion bound to the fixed-prefix determinant cannot by itself remove the first-width singleton endpoint; a proof there needs a genuinely additional cancellation, congruence or physical-divisor mechanism. This is a scaling obstacle, not an existence claim.

## Reduced divisors for the complete normalized core

If additionally D=2K−s divides K, put A=K/D and S=2A−1. Then K=DA, s=DS and gcd(A,S)=1, so the exact common input/output divisor is

    gcd(K,σ(K))=D,

which divides the same E. For the exterior determinant,

    C=DS P,  B=DA∏(p_i−1),
    J=D[S P−(S+1)∏(p_i−1)],
    gcd(C,B)=D gcd(SP,∏(p_i−1)).

The last equality uses both gcd(A,S)=1 and gcd(A,P)=1. Thus it is the reduced normalized index, not an unrelated smooth divisor, that can sharpen J≥gcd(C,B). At the three-singleton first width, p_i∼3S imply p_j<2p_i and p_i>S eventually, so gcd(P,S∏(p_i−1))=1 and the common factor reduces further to D·gcd(S,∏(p_i−1)). Its normalized factor is at most S, whereas J/D∼SP/(3S²) is order S². Hence even full reduction by this gcd cannot alone eliminate the order-S slack in the determinant estimate. The exact-excess divisibility D|E and the separate physical divisor identities remain essential; none of these gcd relations implies that S or every smooth divisor of σ(K) divides D.

For a genuinely fixed K and fixed L>1, (6) has an important limitation: it forces r≫_K q, so q>2.31 sL^r cannot persist as q→∞. The displayed bounded-band exclusion is therefore useful, if at all, at finite scales or for a varying near-perfect K or varying L; it is not an unbounded-prime theorem for a fixed core. This prevents mistaking the rank-adaptive inequality for a uniform support bound.

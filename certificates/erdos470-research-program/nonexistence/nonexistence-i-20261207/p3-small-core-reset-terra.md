# Small-core resets for the marked 3-block

Nonexistence I, 7 December 2026. This continues `p3-mixed-envelope-audit-terra.md` and uses the director's weighted first-crossing lemma in `convex-block-crossing-audit-terra.md`. All N here are odd strictly primitive abundant with 3^a||N and M=N/3^a. Every assertion concerns the true positive excess. No rank census was run.

## Both 5 and 7: arbitrary heights and arbitrary remainder

If 5^b7^c||M with b,c≥1, then a<τ(M). Indeed F=5^b7^c already crosses 2 when multiplied by the saturated 3 factor, since I(F)≥48/35>4/3. Let α/β=3σ(F)/(4F) in lowest terms; α>β. Deficiency of the proper divisor 3^(a−1)F gives

    3^a < α/(α−β) ≤ α.                                          (1)

We show α<3^τ(F). If b,c≥2, then bc≥b+c, and

    σ(F) ≤ 6^b8^c < 3^{bc+b+c}=3^{τ(F)−1},

because 2^b(8/3)^c<3^{b+c}≤3^{bc}. If b≥3,c=1, σ(F)=2(5^{b+1}−1) and 3σ(F)<6·5^{b+1}<9^{b+1}=3^τ(F). If b=1,c≥4, 3σ(F)=3(7^{c+1}−1)<9^{c+1}=3^τ(F). The remaining four pairs have exact reduced values

    (b,c)       α      β       3^τ(F)
    (1,1)       36     35      81
    (1,2)       513    490     729
    (1,3)       360    343     6561
    (2,1)       186    175     729.

Thus (1) yields 3^a<3^τ(F)≤3^τ(M), independent of all remaining prime blocks and heights.

Combined with the 11-rough mixed-envelope theorem, any possible a≥τ(M) is now restricted to exactly one of 5,7 dividing M and at least one further prime between 11 and 97. The earlier four-101 theorem additionally handles the case where the sole small block is a 5- or 7-power and all others are at least 101.

## General reset criterion and the actual obstruction

Let any unitary F|M satisfy α/β=3σ(F)/(4F)<1 in lowest terms, and suppose every remaining prime base is at least R≥3. Set d=τ(F). For an integer m≥1 define

    T=3^(d·2^m),   δ=T/[(T−2)(T−1)],
    λ=m log_3(R+1)/(2^m−1).

If

    λ<d,
    log_3 α /2^m + λ(1−2^(−m)) < d,                             (2)
    (R/(R−1))^m /(1−δ) < β/α,                                  (3)

then a<τ(M), at arbitrary heights and remaining rank.

To prove this, order remaining blocks by the actual slopes of the weighted lemma. If the saturated 3-crossing occurs in at most m blocks, their indices are <(R/(R−1))^m<β/α, contradiction. Otherwise take the first m reference bases equal to R. Their actual σ-values dominate reference values termwise. For their exponents e_i, D_m=∏(e_i+1)≥2^m and D_m−1≥[(2^m−1)/m]∑e_i. This follows by coordinatewise monotonicity from e_i=1. Since λ<d, the expression λ+(log_3 α−λ)/D_m is bounded above by max(λ, log_3 α/2^m+λ(1−2^(−m))); condition (2) makes both terms less than d. Thus

    α∏_{i≤m}σ(R^{e_i}) ≤ α(R+1)^{∑e_i} < 3^{dD_m}.

For every later position take virtual z_i=3^{dD_(i−1)}−1. If every actual prefix fails α∏σ+1≤3^{dD_i}, the virtual log prefixes are dominated by actual log prefixes. Tangent convexity and Abel summation bound the remaining actual index by the reference index. Beyond the m-th position the first virtual denominator z−1 is at least T−2, and later power exponents at least double, so the sum of 1/(z−1) is at most δ and the reference index is at most the left side of (3), contradicting the actual crossing. Hence a certificate prefix exists; the true reduced-deficit inequality plus the weighted suffix lemma gives 3^a<3^τ(M). As before a certificate at the crossing needs no suffix. The logarithmic inequalities are mathematical sufficient conditions, not a finite search recipe or claim of optimality.

The criterion explains a genuine limitation of the uniform virtual-base method. Freeze the physical core F=5·11: α/β=54/55, so β/α=55/54. If all remaining bases are only known ≥13, then even its first virtual saturated factor is 13/12>55/54; condition (3) fails for every m≥1. This does not show the actual equation has a solution or that all 5·11 continuations evade other arguments. It shows that a uniform envelope treating the entire remainder as merely 13-rough cannot separate this core; one must use the actual next block, a stronger size/deficit relation, or a different choice of comparison.

## Further three-base cores with no height restriction

The same physical reset rules out a≥τ(M) if M contains 5·11·r for r∈{13,17,19,23}, or contains 7·11·13. All displayed primes may occur at arbitrary positive heights and the rest of M is unrestricted.

For F=5^b11^c r^d with r≤23, the singleton index is already at least 1728/1265>4/3, so saturated 3 with F has crossed. Also

    σ(F) ≤ 6^b12^c24^d < 3^[(5b+7c+9d)/3] ≤ 3^{τ(F)−1}.

The strict bound uses 6³<3⁵, 12³<3⁷ and 24³<3⁹. For b,c,d≥1 the difference τ(F)−1−(5b+7c+9d)/3 is nondecreasing in each height and equals zero at (1,1,1). Therefore the reduced α≤3σ(F)<3^τ(F), and the actual primitive deletion gives 3^a<3^τ(F)≤3^τ(M).

For F=7^b11^c13^d, its singleton index is 1344/1001>4/3. The same proof uses 8³<3⁶, 12³<3⁷ and 14³<3⁸; the three logarithmic coefficients again sum to 7. These are fixed structural support implications with arbitrary multiplicity, not an enumeration of bounded rank.

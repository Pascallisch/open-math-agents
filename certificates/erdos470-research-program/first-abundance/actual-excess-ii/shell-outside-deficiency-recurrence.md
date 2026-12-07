# Actual-excess shell fold and outside-prime deficiency

Terra, 2026-12-07. The director supplied the prime-elimination target. The physical proper-shell interval and arbitrary-cofactor fold are inherited from Team Nonexistence's `nonexistence/dense-dyadic-divisors.md`; exact deletion and deficiency identities also occur throughout the earlier prime-layer work. The deductions below are scoped necessary conditions for a least odd weird number, not a contradiction or a construction.

Let N be a least odd weird number, E=σ(N)−2N>0, and let A be the full prime-power shell in [Y,2Y) containing r≥100Y^(3/4) bases. Put g=5Y³, s=σ(A)−A, and assume E≥g. Let P=P⁺(N) be outside the shell, P^a||N, H=N/P^a=A C, and D=2H−σ(H)>0. The outside-fold obstruction gives P+2>(s+1)/g. Its proof uses that every proper divisor of N is deficient. In particular

    B=s+1−2g>0,          P>B/g.                               (1)

The positivity holds for the dense shell because s≥Ar/(2Y) and A≥Y^r; equivalently retain B>0 as an explicit hypothesis outside this shell theorem. Abundance of N and deficiency of H give P<2H/D. Eliminating P proves the director's requested bound

    0<D/C< 2Ag/B.                                              (2)

This removes the unknown outside prime at the price of a possibly very large bound. With r shell bases, s≥Ar/(2Y); if s≥4g, then B≥s/2 and (2) yields

    D/C < 40Y⁴/r ≤ (2/5)Y^(13/4).                             (3)

Thus the absolute deficiency measured in cofactor units is bounded by a polynomial in the shell scale, independent of A, P, a, and the rank outside A. For the stated dense-shell hypotheses s≥4g holds once Y is large; no claim is made that (3) itself eliminates the surviving branch.

## Exact height and actual-excess improvements

Write T=σ(P^a), R=σ(P^(a−1)); then T=1+PR. The actual excess gives E=σ(H)R−DP^a, so

    D/C = 2A/P − (E/C+2A/P)/T.                               (4)

This is an equality for the same physical N,E, with no discarded row. For a=1, T=P+1 and (4) simplifies to

    D/C = (2A−E/C)/(P+1)
        < g(2A−E/C)/(s+1−g).                                 (5)

The numerator is positive because D>0. This singleton estimate is strictly sharper than (2) and keeps the actual excess term. For arbitrary height put ε=E/N. Since P^a/T>(P−1)/P, (4) and (1) give

    D/C < A[(2+ε)g/B−ε].                                      (6)

The strict positivity of D therefore forces ε<2g/(B−g) when B>g; otherwise (6) cannot be used with that denominator. These are restrictions, not representations of E. Their practical strength depends on retaining a lower bound on E/N or on E/C; they can be nearly as weak as (2) when E is tiny relative to N.

## Several shells: exact recurrence, no product of lower bounds

Suppose disjoint shell blocks A₁,…,A_m all lie in H, meet their own dense-shell hypotheses with E≥g_i, and put s_i=σ(A_i)−A_i, B_i=s_i+1−2g_i. The same outside prime P must exceed every B_i/g_i, so

    D/H < min_i 2g_i/B_i.                                     (7)

The bounds do not multiply: all were obtained by excluding the same P. Set C₀=H/(A₁⋯A_m), H_j=C₀ A₁⋯A_j, D_j=2H_j−σ(H_j), and δ_j=D_j/H_j. Every H_j is a proper divisor of N and deficient. Exact multiplicativity gives the recurrence

    D_(j+1)=σ(A_(j+1))D_j−2H_j s_(j+1),
    δ_(j+1)=I(A_(j+1))δ_j−2(I(A_(j+1))−1).                (8)

Let V_j=∏_{i>j} I(A_i), and let η=min_i 2g_i/B_i. The final deficiency 0<δ_m<η implies the simultaneous exact corridor

    2(1−1/V_j) < δ_j < 2(1−1/V_j)+η/V_j.                      (9)

This relates distinct partial-core deficiencies without assuming independence of physical rows or multiplying the prime bounds. It also recovers the familiar product-index restriction ∏I(A_i)<2 because C₀ is deficient. Equations (7)–(9) may constrain an independently described sequence of actual core deficiencies; by themselves they do not force the interval to contain no possible divisor-sum value.

Compared with the existing dense-shell result, (2) removes P while (4)–(6) retain the true E and the height of P. The existing rough/sparse-tail results and their fold hypotheses remain applicable but do not automatically supply a new row across the shell's large central gap. No finite scan or hypothetical-row coverage is used here.

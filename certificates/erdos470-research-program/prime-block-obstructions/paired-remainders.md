# Two small remainders in the divisor sum of a least odd weird number

**Theorem.** Suppose N is odd and abundant and every proper divisor is deficient. If r is any odd prime with r²|σ(N), then

    N ≫ r^(19/8),     equivalently r ≪ N^(8/19).

The constants are absolute. Any least odd weird number would satisfy the hypotheses. The excess σ(N)−2N, the number of prime divisors of N and their exponents are arbitrary. The proof also gives N≫r^(3+1/6) when r³|σ(N), with no congruence condition on r. These estimates concern a prime factor of the divisor sum of a hypothetical candidate, and do not decide the existence of N.

Team Nonexistence identified the terminal polynomial relating two prime-power suppliers and derived the needed size bounds. The director found that reducing it at 0 and 1 simultaneously forces a quadratic with negative discriminant. Team Existence independently checked the two remainders and estimates, including unequal multipliers. The literature scout identified the preceding loss at the last denominator. Team Nonexistence independently eliminated (4,2) by a coefficient argument and (6,2) by a square-gap argument.

## Reduction to the last two factors

Write σ(N)=B rᵏ for k=2 or 3. A higher valuation immediately implies N≫r^(k+1), since deleting one prime gives σ(N)<3N. The primitive saturation argument in [the denominator proof](output-prime-denominator.md) gives r≪ₖB^(2^(k−1)) if fewer than k factors supply r, or if the iteration stops before all supplier bases are selected. The same bound applies if the smallest supplier prime is at most a constant times the largest multiplier. To justify each asserted Big-O estimate one can assume a contrary sequence on which r divided by the claimed power of B tends to infinity and discard these alternatives. On such a sequence the smallest supplying base divided by the largest multiplier tends to infinity and every supplying base is o(r). Every supplier has σ(qᵉ)=s r with q>s, r∤s. If e+1 factors nontrivially, the two geometric factors both exceed s and must both contain r, impossible. The remaining e=1 gives q+1=sr, impossible for q=o(r). All supplier exponents are thus even.

Take the two largest supplier bases q<p with respective exponents e,f and multipliers S,T. Let h be the unitary complement to all suppliers, and write H=h∏(u−1), W=σ(h)∏u over all earlier supplying bases u. If there are none, H=h. The same saturation argument bounds q≪H and r≪Hqp. In particular

    HST ≫ r^(1−1/e−1/f),        HST ≫ r^(1/e).

Here qᵉ≍Sr and pᶠ≍Tr with absolute constants. If either e=2, or e,f≥4, these inequalities give HST≫r^(1/2). If f=2 and e≥8 they give HST≫r^(3/8). The outstanding pairs are (4,2) and (6,2). We prove HST≫r^(3/8) for both.

## Evaluation at 0 and 1

Put e=2j for j=2 or 3, f=2. Suppose HST=o(r^(3/8)). In fact the computation below excludes q^(2j−1)/(HST)² tending to infinity for any fixed j≥2. Set

    Δ=Wqp−2H(q−1)(p−1),     d=2H−W,     a=dq−2H.

The completely saturated divisor-sum index is greater than I(N)>2, so Δ>0. For a largest multiplier M among *all* suppliers, primitive deletion gives I(N)−2<2/(rM−1). Each error on replacing a complete finite prime-power index by its saturated index is relatively O(1/(rM)), because the smallest supplier exceeds M and each prime power is at least 2r/3. There are at most k factors and I(N)<3, giving

    Δ ≪ₖ Hqp/(rM) ≪ₖ H/q^(j−1).

Here p≍qʲ√(T/S), r≍q^(2j)/S, and √(ST)≤M. As Δ=2H(q−1)−ap, one has a>0 for large q and

    a ≪ H√(S/T)/q^(j−1).

The identity S(p²+p+1)=T(1+q+⋯+q^(2j)) is exact. Use ap=(dq−a)(q−1)−Δ. Reducing ap modulo q gives a−Δ; reducing it modulo q−1 gives −Δ. After multiplying the identity by a² the differences

    S(Δ²−3aΔ+3a²)−Ta²,
    S(Δ²−aΔ+a²)−(2j+1)Ta²

are divisible by q and q−1, respectively. Each has absolute value Oⱼ,ₖ((HST)²/q^(2j−2)). If q^(2j−1)≫(HST)² with sufficiently large constant, both must equal zero. Put ρ=T/S>0. Their difference gives Δ/a=1+jρ. Substitution yields j²ρ²−(j+1)ρ+1=0. Its discriminant is −(3j+1)(j−1)<0. Thus (HST)²≫q^(2j−1)≫r^((2j−1)/(2j)). For j=2 this gives HST≫r^(3/8) and for j=3 it gives HST≫r^(5/12).

## Consequences

For k=2, HST=hST≤σ(h)ST=B. Hence r≪B^(8/3), which gives the stated bound on N. For k=3 suppose r/B⁶ were unbounded. The [cubic reduction](cubic-output.md) forces the exact ordered pattern (10,4,2). If the first supplier u has multiplier s, then HST≤h u ST≤B r^(1/10), since u¹⁰<sr and B=σ(h)sST. But HST≫r^(3/8), giving B≫r^(11/40), inconsistent with r/B⁶ being unbounded. Thus N≫r^(19/6). The argument leaves open how often a prime r has such multiplicity in σ(N) and how the surviving proper-divisor sums behave.

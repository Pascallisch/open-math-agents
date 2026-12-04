# Prime powers dividing the divisor sum at fixed excess

Fix integers E>0 and k≥1. If N is odd and weird, σ(N)=2N+E, and the odd prime r satisfies r^k|σ(N), then

    N ≫_(E,k) r^(k+1/2^k).

The constants can be computed from the inequalities in the proof. Both N and its number of input prime factors are unrestricted. For k=2 the [two-supplier argument](output-square-refinement.md) is stronger. The extra exponent in this theorem is positive at every fixed k. Team Nonexistence found the argument. The director independently checked its divisor-sum factorization, the integer gap and the iteration.

Put B=σ(N)/r^k. We prove r≪_(E,k)B^(2^k). We may assume r is sufficiently large in terms of E and k. If r|B, then r≤B. Otherwise r^k is the full r-part of σ(N). Take every full input prime power P_i=p_i^a_i whose divisor sum is divisible by r. Their number m satisfies 1≤m≤k. The remaining unitary divisor h has σ(h) dividing B, so h≤B. Also h is deficient. Indeed, a perfect h would give a semiperfect multiple N. If σ(h)≥2h+1, multiplicativity gives E≥∏P_i≥2r/3 since σ(P_i)≥r and σ(P_i)≤3P_i/2. This fails at large r.

For a subset J of these suppliers define the rational numbers and integer

    A_J = (σ(h)/h) ∏_{i∈J} p_i/(p_i−1),       D_J=h ∏_{i∈J}(p_i−1).

Then A_J differs from 2. At J empty this follows from deficiency. Otherwise the largest prime in J divides the numerator σ(h)∏p_i, while it does not divide 2D_J, by coprimality with h and its size. Thus |A_J−2|≥1/D_J. This use of the largest selected prime applies even when an unselected base is larger.

The exact divisor-sum index for a selected factor is (p_i/(p_i−1))(1−p_i^(−a_i−1)). The relative correction is O(1/r) since P_i≥2r/3. Each unselected factor has index between 1 and 1+1/(p_i−1). Write u for the least unselected prime when there is one. Comparing products of at most k bounded factors with I(N)=2+E/N gives

    |A_J−2| ≪_(E,k) 1/r + 1/u.

Indeed I(h)<2, all factors lie below 3/2, and N≥2r/3. When J contains all m suppliers the second term is zero. Therefore either r≪_(E,k)D_J or u≪_(E,k)D_J. In the latter case add the new supplier to J; then D_new=D_J(u−1)≪_(E,k)D_J². Starting at D_empty=h≤B, at most k such steps yield r≪_(E,k)B^(2^k). Since 2N+E=B r^k, the asserted bound follows for large r, and one can absorb bounded r by adjusting the constant.

## Uniformity when the excess varies

For k≥2 and r>2E the same lower bound holds with a constant depending only on k. In the proof the cofactor is still deficient since 2r/3>E. Moreover 2N+E≥r^k gives N≥r²/3 for odd r≥3, so E/N≤2/r with an absolute constant. The product estimate and the finite iteration now have constants depending only on k. This observation by the director permits E to vary with N throughout this range.

## A bound at every excess for a least odd weird number

Team Nonexistence observed that the argument also works for a primitive odd weird N at every positive excess, with a constant depending only on k. Here primitive means no proper divisor is weird. Every proper divisor must be deficient: a semiperfect divisor gives a semiperfect multiple, and an abundant divisor without a semiperfect representation is itself weird. In particular, for any full supplier P=p^a with cofactor h₀ we have σ(N)=pσ(N/p)+σ(h₀)<2N+σ(N)/σ(P). Hence

    E/N < 2/(σ(P)−1) ≤ 2/(r−1).

This directly controls the error E/N in the product comparison and ensures 2N+E≤3N. The cofactor left by all suppliers is deficient. Thus for every fixed k≥1 and every odd prime with r^k|σ(N), a primitive odd weird number satisfies N ≫_k r^(k+2^(−k)), uniformly over all E. Any least odd weird number would be primitive. The proof supplies a necessary condition on such a number irrespective of its excess.

## An improvement when the positive excess is fixed

The literature scout sharpened the last step of the saturation argument. For fixed E,k the lower bound is N ≫_(E,k) r^(k+1/(2^k−1)). Order the m≤k supplying prime bases q₁<⋯<q_m. If the preceding dichotomy yields r≪D before all m steps, then r≪B^(2^(m−1)). Otherwise q₁≪h and each subsequent base is O(D) at its predecessor. On the full set J, the relative error in replacing each prime-power index by its limiting value is O(1/(r q₁)), since every P_i≥2r/3. Consequently

    1 ≤ D_J(A_J−2) ≪_k D_J/(r q₁) + O_k(E D_J/N).

The last term is O_k(E q₁/r), since D_J/N=∏(q_i−1)/P_i and the first P_i≥2r/3. Either r≪_(E,k)q₁≪_(E,k)h, or we may absorb this term and obtain r≪_k D_J/q₁. The iteration after the first supplier gives D_J≪_(E,k)(h q₁)^(2^(m−1)). Dividing by q₁ and using q₁≪_(E,k)h yields r≪_(E,k)h^(2^m−1)≪_(E,k)B^(2^k−1). This also handles m=1. The two-supplier estimate remains stronger at k=2.

In a least odd weird number N, any odd prime r with r² dividing σ(N) satisfies r ≪ N^(8/19). At r³ dividing σ(N), one gets N ≫ r^(19/6). Both bounds apply at arbitrary excess and input rank. The director’s congruences modulo q and q−1 eliminate both exceptional terminal exponent pairs. [Paired remainders and attribution](paired-remainders.md) · [General denominator argument](output-prime-denominator.md)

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

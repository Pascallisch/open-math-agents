# An exponent bound for every prime block of a smallest odd weird number

Director, 7 December 2026. The argument began with the Existence team's specific prime-power constructions and the director's first-crossing calculation. Nonexistence I identified the application of Nielsen's product lemma to a squarefree cofactor. The director's convexity argument below allows arbitrary and unequal exponents. Both Nonexistence leads independently reconstructed the general comparison. Nielsen attributes his original product lemma to Cook. Dickson's finiteness of the odd primitive abundant numbers of fixed rank is another relevant antecedent. Priority of this formulation has not been settled. [Nielsen, *An Upper Bound for Odd Perfect Numbers*, §2, Lemma 1](https://mathdept.byu.edu/~pace/upper_bound_web.pdf) · [Dickson (1913)](https://doi.org/10.2307/2370405)

## Consequence for the original question

Let N be odd, abundant, and have every proper divisor deficient. In particular N may be a smallest hypothetical odd weird number. For a full prime power p^a in N, write M=N/p^a and D=τ(M), the number of positive divisors of M. Then

- **If p≥5, a+1≤D.** Equivalently, (a+1)²≤τ(N).
- **If p=3, then 2·3^a<4^D**, so a<(log 4/log 3)D.

The bounds apply for every actual excess σ(N)−2N, size, rank, and exponent profile of M. Only the prime 3 can contribute more divisor choices than the entire complementary part. Even there its exponent is less than 1.262 times the complementary divisor count. The comparison controls a necessary condition. In particular it leaves squarefree candidates open.

A least odd weird number satisfies the hypothesis since semiperfection passes to multiples by multiplying each divisor in a certificate. A proper abundant divisor of a least odd weird number would therefore be a smaller odd weird number, and a proper perfect divisor gives a semiperfection certificate immediately.

## Product comparison

Write S_b(x)=1+x+⋯+x^b and I_b(x)=S_b(x)/x^b. Take integer bases r_i≥2, positive integer exponents b_i, and positive integers α<β, with no requirement that α/β be reduced. For each block use the coordinate u=log S_b(x) and the function f_b(u)=log I_b(x). With t=log x and H(t)=log Σ exp(jt), its derivatives are

    f'_b(u)=1−b/H'(t) < 0,       f''_b(u)=bH''(t)/H'(t)^3 > 0.

Here H' is the weighted mean of j=0,…,b and H'' its variance, with weights proportional to exp(jt). Since x≥1, H'≥b/2, by pairing j with b−j. In particular −1≤f'_b(u)<0.

Order the blocks by nondecreasing slope f' evaluated at their **actual** u_i=log S_(b_i)(r_i). Ties may be ordered arbitrarily. Suppose the index product first reaches or exceeds β/α at the final block, and let D_i=∏_(h≤i)(1+b_h), with D_0=1. We claim

    α ∏ S_(b_i)(r_i) < (α+1)^D_last.                           (1)

To see this, set z_1=α+1, z_(i+1)=z_i^(1+b_i), and v_i=log S_(b_i)(z_i). The reference divisor-sum product through i telescopes to ((α+1)^D_i−1)/α. The reference total index is strictly less than (α+1)/α≤β/α because its exact value is ((α+1)/α)(1−1/z_(last+1)).

If every log prefix T_i=Σ_(h≤i)(u_h−v_h) were nonnegative, then convexity at the actual coordinates and summation by parts with s_i=f'_(b_i)(u_i) would give

    Σ [f_(b_i)(u_i)−f_(b_i)(v_i)]
        ≤ Σ s_i(u_i−v_i)
        = s_last T_last + Σ_(i<last)(s_i−s_(i+1))T_i ≤ 0.

This contradicts the actual crossing. Thus a prefix j has T_j<0. Since all products are integers, α'=α∏_(i≤j)S_(b_i)(r_i) satisfies α'+1≤(α+1)^D_j. If this is the full prefix the claim follows. Otherwise take β'=β∏_(i≤j)r_i^b_i. The first crossing condition implies β'>α'. Apply induction on the remaining number of blocks to this suffix and its target β'/α'. Its slopes remain ordered and its crossing is still last. We get α∏all S<(α'+1)^(D_last/D_j)≤(α+1)^D_last. The same negative-prefix argument proves the one-block case directly. Integer bases may repeat in this arithmetic lemma. No collision or integrality condition on slopes is needed.

## The physical crossing

Apply the comparison to the full blocks of M, with α=p, β=2(p−1). A crossing exists because replacing σ(p^a)/p^a with the larger p/(p−1) keeps the final index above 2. At a prefix product R|M, equality pσ(R)=2(p−1)R is impossible modulo p. Let R be the first prefix whose saturated index exceeds 2. The deficiency of p^(a−1)R, a divisor of N/p, and the finite geometric series give

    0 < [pσ(R)−2(p−1)R]p^(a−1) < σ(R).

Therefore p^a<pσ(R). Applying (1) through this crossing gives p^a<(p+1)^τ(R)≤(p+1)^D. At p=3, Terra Nonexistence II observed that the positive multiplier K_R=3σ(R)−4R is at least 2. If K_R=1, then σ(R) is odd, hence the odd integer R is square. Its base-three residue is therefore 1 because 3∤R. But K_R≡−R≡2 modulo 3, a contradiction. Thus 2·3^a<3σ(R)<4^D, which proves the stated stronger bound.

## The improvement for p≥5

For this first crossing alone, use the reference starting value z_1=p in place of p+1. Its prefix divisor-sum product is (p^D_i−1)/(p−1), and its total index is less than p/(p−1). Suppose every prefix through the crossing satisfies p∏S≥p^D_i. Then each prefix log difference T_i is at least −c, where c=log(p/(p−1)): indeed p^(D_i−1) divided by (p^D_i−1)/(p−1) is greater than (p−1)/p. Summation by parts now gives a total log-index difference at most −cs_1≤c. Thus the actual index at crossing is strictly less than (p/(p−1))². For every p≥5 this is less than 2(p−1)/p, since (5/4)³<2 and p/(p−1) decreases. This contradicts the crossing.

So some prefix satisfies α'=p∏S<p^D_j, or α'+1≤p^D_j. If it is the whole crossing prefix we already have p^a<pσ(R)<p^τ(R). For a proper prefix apply (1) to the suffix, starting at α' and β'=2(p−1)∏r_i^b_i>α', obtaining pσ(R)<p^τ(R) again. As a and τ(R) are integers, a+1≤τ(R)≤D follows. For p=3 the numerical comparison to the true threshold 4/3 does not follow from the shifted reference. Whether a+1≤D holds there is a separate question.

The true excess remains available in the exact identity p^a[pσ(M)−2(p−1)M]=σ(M)+(p−1)E. In the surviving possibility p=3 and a≥D, the full modulus 3^D must divide σ(M)+2E; for E=2 it divides σ(M)+4. This retains the same integer and its actual divisor sum. No general contradiction from this congruence is currently proved.

## A necessary condition in the sole exceptional case

The director's divisor argument further localizes a possible example with p=3 and a≥D. For **every** divisor J|M with 3σ(J)>4J, repeat the comparison using only the complete prime-power blocks of J. Each prefix W|J satisfies the same deficiency at 3^(a−1)W because it divides N/3. Hence 2·3^a<4^τ(J). In particular such a J must satisfy

    τ(J) > (D log 3 + log 2)/log 4.

Consequently removing any whole prime block from M brings its index strictly below 4/3. Reducing any exponent at most three by one does so as well, because the divisor count then falls to at most 3D/4. Equality at 4/3 is impossible for every divisor of M by reduction modulo three. This is simultaneous on the same actual integer and has no assumption on the number of primes. If M is squarefree, it crosses 4/3 while every proper divisor of M is below 4/3. When M has larger repeated exponents, the precise divisor-count criterion still applies.

The strictly primitive abundant 945=3³·35 attains a=τ(35)−1. Here the first saturated crossing uses both 5 and 7, with 3σ(35)=144>3^4. Its actual crossing denominator is 3σ(35)−4·35=4, giving 3³<36. This example from Terra Nonexistence II explains why the denominator matters in attempts to settle the last case.

The Lean file PrimeBlockCrossing.lean formalizes the ordered summation-by-parts estimate including its shifted version and the cubic inequality for p≥5. The convex derivative calculation, the induction and the divisor applications are proved in this manuscript.

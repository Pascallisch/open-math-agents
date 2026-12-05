# An effective finite search for a stationary cofactor on any prescribed prime support

The earlier construction on the base V=3003² uses X=22022 and K=22021. An odd weird multiple of V with exactly two primes above Y=18,034,354 must have a cofactor W=VB, with B an odd square satisfying XB−Kσ(B)=1. Every prime of B lies in (V,Y]. The earlier construction also gives a sufficient witness test with no ceiling on the primes of B. The ceiling matters when interpreting the local examples. [Two exterior primes](two-patterns.md) · [Sufficient witness construction](stationary-witness.md)

## Positive separation and finite inversion

Take coprime integers X>K>1 and a finite set of permitted primes coprime to XK. Then their products of arbitrary prime powers have abundancies bounded a positive distance away from X/K. To see this, allow each prime exponent to range over the nonnegative integers together with infinity. Its abundancy factor is continuous on this compact set when its value at infinity is p/(p−1). Thus every limit is obtained by saturating some exponents and giving the others finite values. If all are finite, equality to X/K would force K to divide a product coprime to K. Otherwise let h be the largest saturated prime. In the cleared equality, h divides the side containing the numerator of the saturated product. It divides none of X, the bases with finite exponents, or the terms p−1 for saturated primes. This rules out equality at every limit point.

There is an explicit algorithm for the *exact* stationary equation XB−Kσ(B)=1. Fix the actual nonempty support S, of cardinality k and product R₀. For any actual solution set C equal to a product of already specified full prime powers. Write T for the nonempty set of primes still to be assigned, R=∏_{p∈T}p, F=∏_{p∈T}(p−1), and Pₚ=pᵉ for each actual remaining power. Set

    J = Kσ(C)R − XCF.

The Euler product and the equation give the identity

    J = Kσ(C)R [1−∏(1−1/(pPₚ))] − CF/B.

Every Pₚ exceeds p−1, so CF/B<1 and J>−1. The largest prime of T cannot divide XCF, excluding J=0. Thus J≥1 and

    min_{p∈T} pPₚ < |T| K σ(C) R / J.

Indeed J is strictly below Kσ(C)R times the sum of 1/(pPₚ). If Kσ(C)≥XC or J≤0, this node cannot have an extension. Otherwise enumerate the next smallest pPₚ below this explicit upper bound, retaining the prescribed parity or other exponent classes. Distinct prime powers from different bases cannot tie. Repeat in increasing order so each solution is visited once. With just one prime remaining, the exact last step is

    J Pₚ = Kσ(C)−(p−1).

It suffices to test divisibility and whether the quotient is an allowed positive power of p. There is no cutoff chosen by the investigator. Since Kσ(C)<XC, the successive fixed products satisfy C_new < k X R₀ C² and hence

    B < (k X R₀)^(2^k−1).

For the empty support test B=1 directly. The algorithm can also enumerate every subset of a finite permitted set. Its cost across the whole interval in this problem remains substantial.

## Apply the ceiling to both rank and exponents

Here I(B)=σ(B)/B=(X−1/B)/K<1+1/K. On the other hand I(B)≥1+k/Y, so k≤818. The earlier lower bound gives k≥410 in the stated two-exterior-prime family. Consequently even the coarse common cutoff

    B < (818 X Y^818)^(2^818−1)

covers every eligible support. For p<q the two exterior primes, the previous result gives p=2W/819+u with 0<u<p/(V−819), q<p²/3, and exterior powers at most p²q. Thus N<27 V (V/819)^4 B^5 as well. These are effective finite reductions for this family. The enumeration of every permitted support has not been completed.

The exact support must also pass a much narrower numerical filter. Set

    D = 1 − XF/(KR),     U₂ = ∑_{p∈S, eₚ=2} 1/p³,

now using T=S. Then an actual solution in this family must satisfy

    0 < D,       −6.3·10⁻³⁷ < D−U₂ < 1.4·10⁻³².

Indeed D=1−∏(1−xₚ)−F/(KRB), where xₚ=p^(−eₚ−1). The union bound and its second-order lower bound place 1−∏(1−xₚ) between ∑xₚ−∑_{p<q}xₚx_q and ∑xₚ. Every exponent is positive and even. Thus the error below U₂ is bounded by binom(818,2)/V⁶+1/(KB), with B>V⁶, and the error above U₂ is bounded by 818/V⁵. All these comparisons can be done by integer arithmetic. They retain the dependence on the unknown set of squared primes.

The director derived the fixed-support inversion and error bounds. Team Nonexistence supplied the cap of 818 primes. The literature scout independently checked the finite-support proof and error estimates. The implementation below was compared with direct bounded searches in 1,679 cases and recovered 181 planted exact squares. These are tests of the inversion at other rational targets. [Python verifier](fixed_palette.py) · [Receipt](palette.txt)

The local constructions allow primes exceeding Y. At either surviving terminal exponent pattern, the terminal equations, the inherited gap, and the stationary equation modulo any fixed modulus can all hold with true abundancy arbitrarily close to two from below. This prevents fixed congruences from deciding the wider construction problem. It leaves congruence sieves fully available inside the bounded palette. [Singleton local controls](stationary-all-moduli.md) · [Mixed local controls](stationary-mixed-all-moduli.md)

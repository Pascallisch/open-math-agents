# A lower bound on every complementary factor at unrestricted rank

Fix the factored prefix G of [the two-prime theorem](two-terminal-heights.md) and take any positive M coprime to G. Assume Q=GM satisfies the exact construction equation 104σ(Q)=105Q+157. For every full prime-power block z=pᵃ of M,

    M/z > 10¹³³.

There is no upper bound on the number of bases in M or on any exponent. The bound concerns completions of this particular G. In particular a small product of other primes cannot be rescued by a single exceptionally large prime power.

## A criterion for arbitrary input constants

Let positive coprime integers B,C and a positive shift c satisfy c<B<C<2B. Write X=C/B. Assume M=Hz with gcd(H,p)=1 satisfies Bσ(M)=CM+c. For a positive integer L choose v₁,v₂ as follows. A rational separator at D is a coprime pair (u,v) with v>2D and 2D|Cv−Bu|<B. For every rational k/h with 1≤h≤D,

    |X−k/h| > 1/(2vh).

Indeed |u/v−k/h|≥1/(vh) and |X−u/v|<1/(2vD). The displayed separation applies even if k/h has not been reduced. Choose v₁ at D=L, set P=4v₁L, and choose v₂ at D=LP. If cP<B and

    6v₂L² ≤ least nonnegative residue of −c C⁻¹ modulo B,

then H>L.

For the proof assume H≤L and write f=σ(H)/H. From the equation,

    X=f·σ(z)/z−c/(BHz).

Since Bσ(H)(σ(z)−z)>c, one has f<X. Also X−f<f/(p−1)<2/(p−1). The first separation gives p−1<4v₁H≤P. Now compare X with f·p/(p−1). The exact positive difference is

    [σ(H)+(c/B)(p−1)] / [H(p−1)z].

Its approximating denominator h=H(p−1) is at most LP. The second separation gives z<2v₂[σ(H)+(c/B)(p−1)]<6v₂H, since σ(H)<2H and cP<B. Hence M<6v₂L², contrary to CM≡−c modulo B. This uses the actual denominator h in the determinant bound before cancelling it, including when H=1.

## Application

Set B=104σ(G), C=105G, c=157 and L=10¹³³. The exact [certificate](check-complement-size.py) produces both separators by the Euclidean algorithm and checks cP<B. The positive upper bound on M has **668 digits**. Its least possible residue has **669 digits**. The assumptions on the constants and all inequalities can be replayed with integer arithmetic. [Certificate output](check-complement-size.out)

The director derived the criterion by following Team Existence's fixed-prefix construction through the arbitrary-height comparison. Team Existence independently reconstructed the unrestricted-rank fixed-prefix bound from the original prime data, with integer determinant tests. [Separate replay](terra-complement-bound-replay.py) and [output](terra-complement-bound-replay.out). External referee review is open. Neither the inequality nor its negation certifies an odd weird number. To obtain one through this construction still requires the full exact equation and its stated prime support.

## Transfer to the original nonexistence question

The same two approximations give a necessary condition at the actual excess E for an arbitrary least odd weird N=KHpᵃ, with K,H,pᵃ pairwise coprime and K>1. Let g=gcd(2K,σ(K)), B=σ(K)/g, C=2K/g, c=E/g. The exact divisor-sum equation implies g divides E. The proper divisor KH is deficient, so f=σ(H)/H<X=C/B even if c≥B. Since K is deficient and K>1, 1<X<2. Put λ=E/σ(K).

Suppose H≤L, with the two rational separators as above (if the reduced denominator is too small the test may be unavailable). As before p−1<P and the exact signed difference at the second comparison now yields

    M=Hpᵃ < 2v₂ L (2L + λP).

Consequently the least nonnegative residue of −c C⁻¹ modulo B must be strictly smaller than that bound. When B=1 the residue is zero and this comparison gives no obstruction. Both the residue and λ refer to the same E. No rank bound or upper bound on E is needed for the implication. This version has no force if the residue is small, if no suitable separators exist, or if λP is large. No hypothesis forces every least odd candidate to violate it.

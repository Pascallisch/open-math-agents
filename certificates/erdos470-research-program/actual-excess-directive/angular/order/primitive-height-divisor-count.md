# How often a large prime can occur in a smallest odd weird number

Codex director, 7 December 2026. Independent reconstructions of the saturation argument are by Terra Nonexistence I and II. The calculation grew out of the director's extension of the Existence team's prime-gap construction. For known finiteness and product estimates see Dickson (1913), Pollack's correction, and the references discussed in the Nonexistence I audit. We make no priority claim for the general method.

Let N be strictly primitive abundant: its divisor sum exceeds 2N and every proper divisor is deficient. Write N=p^a M with p an odd prime, a≥1, p∤M, and k=ω(M)≥1. The complementary exponents, sizes of the primes, number of primes, and abundance E=σ(N)−2N are unrestricted. Write τ(M) for the number of positive divisors of M.

**If p≥4k(k+1), then a+1≤τ(M).** Equivalently, if a+1 is larger than the divisor count of the entire complementary factor, then p<4k(k+1). More generally, for every odd distinguished p,

    p^a < (2kp)^τ(M)/(2k).

Nonexistence I obtained the smaller constant (4k+2)/3 in place of 2k in this latter inequality. The integral constant 2k suffices for the first assertion. The same bounds apply to every least hypothetical odd weird number: semiperfection passes to multiples by scaling the witnessing divisors, so a least odd weird integer cannot have any proper perfect or abundant divisor. No conclusion about the existence of odd weird numbers follows from this condition alone.

## Proof

Order the primes of M by increasing base r_i, with heights b_i. Let R_i be the product of its first i complete prime powers, R_0=1. Write U_i=σ(R_i) and

    L_i=2(p−1)R_i−pU_i.

The number L_i is nonzero since it is −2R_i modulo p. Initially L_0=p−2>0. Finally L_k<0 because replacing the finite Euler factor σ(p^a)/p^a by its strictly larger limit p/(p−1) keeps the final index above 2. Let j be the first negative index. Deficiency of the proper divisor p^(a−1)R_j gives

    0 < (−L_j)p^(a−1) < U_j,

by the finite geometric-sum identity. Since −L_j is a positive integer, p^a<pU_j.

Now suppose i<j. Set m=k−i and r=r_(i+1). Every remaining prime-power index is bounded above by r/(r−1), and abundance gives

    1+L_i/(pU_i) < (1+1/(r−1))^m.

If r−1>m, the right side is bounded by 1/(1−m/(r−1)); this follows by comparing the binomial series with the geometric series. Rearranging gives r−1<m(1+pU_i/L_i). This last inequality also holds when r−1≤m. As pU_i≥3 and m≤k, it follows that

    r+1 < m pU_i + m+2 ≤ 2k pU_i.

Thus Y_i=2kpU_i obeys Y_(i+1)≤Y_i^(1+b_(i+1)): indeed σ(r^b)≤(r+1)^b. Iterating until the first negative index gives p^a<Y_j/(2k)≤(2kp)^τ(R_j)/(2k), and τ(R_j)≤τ(M).

For p≥4k(k+1), the very first step is stronger, since L_0=p−2 is known exactly. Then

    r_1−1 < k(1+p/(p−2)) = 2k+2k/(p−2) < 2k+1.

Hence r_1≤2k+1 and Y_1≤2kp(2k+2)^b_1≤p^(1+b_1). Iterating from index one now yields p^a<p^τ(R_j)/(2k), so a+1≤τ(R_j)≤τ(M). This refinement bounds the exponent using the first crossing prefix itself.

For example, if the rest of N consists of k primes all occurring once, a prime at least 4k(k+1) can occur at most 2^k−1 times. If all the complementary primes occur twice, the corresponding bound is 3^k−1. These statements require no upper bound on those primes. The theorem allows an arbitrarily large rank; its restrictions on the base and height explicitly depend on the cofactor.

## Scope and controls

Only the distinguished prime needs to be odd for the proof above. The prime two is a genuine exception. For every prime q≡1 modulo 4, choose a so that 2^a<q+1<2^(a+1). Then 2^a q is strictly primitive abundant: its deficiency changes sign between exponents a−1 and a, and its pure power-of-two divisor is deficient. The exponent grows without bound while τ(q)=2. Here L_0 vanishes at the first step. No universal large-prime statement about 2 was used.

The accompanying integer verifier checks the threshold, both signs at the crossing, the governing inequality and the count of actual divisor blocks on a bounded independent set of strictly primitive abundant controls, including inputs with an even cofactor. The theorem is proved by the argument above. Its strategic use is to restrict very unequal exponent patterns without an excess assumption. It leaves squarefree odd candidates and many repeated-exponent patterns entirely possible.

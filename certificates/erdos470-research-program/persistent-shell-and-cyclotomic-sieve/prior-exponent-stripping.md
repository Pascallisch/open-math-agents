# Stripping a prime from exponent successors

For a positive integer N and a prime ℓ, construct N′ as follows. Keep the ℓ-adic exponent of N unchanged. At every other exact pᵉ∥N write e+1=vℓʰ with ℓ∤v, and replace e by v−1. Then

    N≡N′ mod ℓ,       σ(N)≡0 or σ(N′) mod ℓ.

Fermat gives p^(vℓʰ−1)≡p^(v−1). The geometric-series identity gives σ(pᵉ)=σ(p^(v−1)) times the sum of (pᵛ)ʲ for 0≤j<ℓʰ. This last factor is 1 modulo ℓ if h=0 or if pᵛ≠1 modulo ℓ. Otherwise it is 0. Multiplying proves both congruences even when ℓ divides N. For an odd primitive abundant N of excess E and a nontrivial descent N′<N, the positive deficiency D(N′)=2N′−σ(N′) therefore satisfies

    ℓ | (E+2N′)(E+D(N′)),      ℓ ≤ E+2N′.

## An unknown common prime in an unbounded tail

Fix a deficient odd H and positive E. Suppose N=H T has this excess, (H,T)=1, and every exponent in T has the form ℓᵇ−1 for a single odd prime ℓ and arbitrary positive b. If ℓ∤T then T≡1 mod ℓ and σ(T)≡0 or 1 mod ℓ. Thus ℓ divides (E+2H)(E−E(H)), where E(H)=σ(H)−2H. This argument does not require ℓ-free exponent successors in H, since H is simply held fixed. If ℓ|T, then T≡0, σ(T)≡0 or 1, giving ℓ | E(E−σ(H)). Consequently even the choice ℓ is finite whenever E≠σ(H). At H=1, E≥2, every allowable ℓ divides (E−1)E(E+1)(E+2).

If all fixed ℓ in this finite list have nontrivial odd-order characters for the squarefree kernel of H and the given E, their union of possible tail prime bases has convergent reciprocal sum. The standard dimension-3/2 sieve at each fixed ℓ gives this conclusion, as recorded by Team Existence. The deficient gap of H then supplies Y(H,E) so no such completion with every tail base above Y(H,E) is abundant, even with unbounded rank, exponents and originally unknown common order. Possible exceptional ℓ must be handled separately when the imaginary quadratic field with square class −2E times the kernel of H has conductor ℓ. This does not handle unrelated prime orders for different tails. For any fixed finite list of inert sieving primes q, an exponent e with e+1 prime larger than them all makes σ(tᵉ) coprime to their product for every base t, showing exactly why a finite residue sieve alone cannot cover arbitrary exponents.

At E=2 with single odd-exponent base p, if every other exponent e has e+1 a power of p then σ(N)≡0 or 1 mod p, while σ(N)≡2 mod p. This eliminates the entire family, including the potentially exceptional order p when p≡3 mod4.

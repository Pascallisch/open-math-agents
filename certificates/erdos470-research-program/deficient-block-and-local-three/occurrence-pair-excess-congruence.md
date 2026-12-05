# Pair-of-occurrences congruence

For any nonsquare integer N>1 with at least two prime-factor occurrences, let τ=τ(N), E=σ(N)−2N, and let G be the gcd of (p−1)(q−1) over pairs of distinct occurrences, allowing equal bases when a prime is repeated. Then

    G | (τ/2−2)(N+1)−(E−2).

Pair each divisor d with N/d. Expanding in prime-factor occurrences gives G|(d−1)(N/d−1); hence d+N/d≡N+1 mod G. Summing all τ/2 pairs and substituting σ(N)=2N+E proves the assertion. The proof does not require N odd or E positive. The occurrence convention is essential: N=45 has G=4 and the displayed expression 60; incorrectly using only distinct bases gives gcd 8, which does not divide 60. The positive-excess control N=3465 has G=4 and E=558; `check-occurrence-pair-congruence.py` checks both examples.

At E=2, for squarefree odd N with k input primes all 1 mod ℓ^s, where ℓ is any odd prime and s≥1, ℓ^(2s)|G and N+1≡2 modℓ. Thus

    ord_{ℓ^(2s)}(2) | k−2.

For ℓ=3 this is k≡2 mod 2·3^(2s−1). A further 3-adic digit refinement holds. Put a_i=(p_i−1)/3^s mod3 and t=(k−2)/(2·3^(2s−1)). Expanding ∏(p_i+1)=2(N+1) modulo 3^(2s+1) gives

    t ≡ Σ_{i<j} a_i a_j (mod 3).

Here 2^(2·3^(2s−1))≡1+3^(2s) mod3^(2s+1), and the first congruence makes k≡2 mod3. If every a_i equals the same nonzero residue, the sum is 1 mod3, yielding k≡2+2·3^(2s−1) mod 2·3^(2s). These are residue-class-conditioned restrictions, not an unrestricted nonexistence theorem. The director proposed the occurrence-pair congruence and equal-digit refinement; the arbitrary-digit and odd-ℓ extensions were checked independently here.

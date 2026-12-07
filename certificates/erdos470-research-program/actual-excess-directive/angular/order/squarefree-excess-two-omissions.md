# How many prime congruences can be omitted at excess two?

Let σ denote the sum of the positive divisors and E=σ(N)−2N. Write an odd squarefree integer N=p₁⋯pₕ with primes in increasing order. Suppose N is abundant. Choose an index j<h, any prime p* outside the first j, and write Pⱼ=p₁⋯pⱼ, C=N/(p*Pⱼ). The empty product is 1. Suppose N/p* is deficient and Pⱼ≤2^(h−1). Then E=2 if and only if both tests pass:

1. N≡−1 modulo 2^(h−1).
2. σ(N)≡2 modulo every prime dividing C.

The conditions use the same physical N. The j smallest primes and any one further prime can be omitted from the second test. An actual odd number with E=2 is weird, since a sum of distinct odd divisors cannot equal 2. Moreover every actual squarefree solution with at least two prime factors has deficient proper divisors: for each p|N, the identity E=pE(N/p)+σ(N/p) with σ(N/p)≥4 forces E(N/p)<0. Odd numbers with fewer than two primes are deficient.

**Proof.** The product σ(N)=∏(p+1) is divisible by 2^h. Thus the first test is equivalent to 2^h dividing E−2. The second gives C|(E−2), and C is odd. By the deletion formula, 0<E<σ(N/p*)<2CPⱼ≤2^h C. The two positive integers E and 2 in this interval are in the same residue class modulo 2^h C, so they are equal (the endpoint 2^h C=2 yields the same conclusion by the absolute-difference argument). Necessity of both congruences at E=2 is immediate.

**A guarantee depending only on rank.** Assume N is strictly primitive abundant, so every proper divisor is deficient. With P₀=1 and I(x)=σ(x)/x, for i<h,

    1−(h−i)/(pᵢ₊₁+1) ≤ [1−1/(pᵢ₊₁+1)]^(h−i)
      ≤ ∏_{q|N/Pᵢ} q/(q+1) = I(Pᵢ)/I(N) < 1−1/(2Pᵢ).

The last strict inequality uses σ(Pᵢ)≤2Pᵢ−1 and I(N)>2. Hence pᵢ₊₁+1<2(h−i)Pᵢ, and induction gives Pⱼ≤(2h)^(2^j−1). Choose the largest j≤h−1 satisfying (2h)^(2^j−1)≤2^(h−1). Then j+1 tests can always be omitted. The guaranteed j grows as log₂ h−log₂ log₂ h+O(1). The bound saves at least two tests for h≥4, three at h=32, and five at h=128. On a factored candidate the actual Pⱼ can give a stronger saving.

**Why both tests matter.** Terra Nonexistence II supplied N=430815=3·5·7·11·373, a strictly primitive squarefree abundant integer of actual excess 66. It passes the first test, since 66≡2 mod 32. With P₁=3 and p*=373 the retained modulus is 385, which does not divide 64. This example also shows why small congruence-compatible excesses must be checked as integers.

**Provenance and scope.** Claude Duet's [C9 return](https://github.com/Pascallisch/open-math-agents/commit/e1aada04c162ee3b15ef0d851fe3f8a9723d3726) treats exact block valuations and their 2-adic balance. The [earlier omission theorem](../../../nonexistence/omitted-prime-block-equality.md) already establishes one-block redundancy at every exponent and bounds the remaining multiplier with multiple omissions. The director combined these ingredients and derived the growing omission guarantee above. Terra Nonexistence II independently verified it and the control. It is a lossless exact witness test on the stated squarefree branch, without a bound on rank or on the candidate. It does not give an integer passing both tests or cover arbitrary squareful inputs.

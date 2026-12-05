# Which squarefree prime classes survive every power of 3?

For odd squarefree N with k≥3 prime factors, write F(x)=∏(1+xᵢ)−2∏xᵢ−2. A positive solution F=0 is an odd weird number, since its excess is two. Fix m≥1 and one class cᵢ mod 3ᵐ for each prime. We classify exactly when the specified classes permit F≡0 modulo arbitrarily high powers of 3. An input divisible by three must be the single fixed prime 3. All other inputs are units.

| Input classes | Necessary and sufficient test |
|---|---|
| One fixed prime 3 | F(c)≡0 mod 3ᵐ, fixing that coordinate at 3. This requires all the others to be 1 mod 3. |
| All units, with at least one −1 mod 3 | F(c)≡0 mod 3ᵐ. |
| All units 1 mod 3, at least one outside 1 mod 3ᵐ | Put s=minᵢ v₃(cᵢ−1)<m. Test F(c)≡0 mod 3^(m+s). |
| All units 1 mod 3ᵐ | 3^(2m) divides 2ᵏ−4, equivalently k≡2 mod 2·3^(2m−1). |

In the third row one may use any integer representatives. For each successful row there is an exact solution over the 3-adic integers in the stated classes. At every prescribed finite precision one can choose **distinct ordinary odd primes** representing its coordinates, by Dirichlet's theorem. The primes can change with the precision. This gives a stopping rule for all searches that only increase the power of 3 for these squarefree classes. The integer equality remains open.

## Proof and the singular classes

F is linear in each coordinate separately. In the first row the derivative in any nonfixed variable is a unit at a root modulo 3. In the second row choose an index for which a different coordinate is −1 mod 3. The derivative is again a unit. In either case if F(c) is divisible by 3ᵐ, changing that coordinate by −F(c)/∂ᵢF(c) gives an exact 3-adic zero in the same classes.

For inputs 1+3ˢuᵢ with s≥1, the constant term at (1,…,1) is C=2ᵏ−4, each linear coefficient is C/2, and each mixed quadratic coefficient is 2^(k−2)−2. Thus F≡C(1+3ˢΣuᵢ/2) modulo 3^(2s). The factor in parentheses is a 3-adic unit. Any solution requires 3^(2s)|C. This entails that k is even, and v₃(4ⁿ−1)=1+v₃(n) for n≥1 gives k≡2 modulo 2·3^(2s−1).

Now suppose s<m. Failure of this necessary rank test precludes a solution and makes the third-row test fail for every representative. When the rank test holds, every derivative is a multiple of 3ˢ and

    ∂ᵢF(c)/3ˢ ≡ −Σ_{j ≠ i} uⱼ   (mod 3).

These residues cannot all vanish. Subtracting them would make all uᵢ equal and (k−1)uᵢ zero mod 3; but k≡2 mod 3 and some uᵢ is nonzero. Choose an index with derivative of valuation exactly s. Replacing representatives mod 3ᵐ leaves F unchanged mod 3^(m+s), since mixed terms in the changes are divisible by 3^(2m). If the test passes, the single-coordinate correction −F/∂ᵢF is a multiple of 3ᵐ and gives an exact root.

For the deepest ball let s=m and suppose 3^(2m)|C. Set the first two coordinates to 1+3ᵐ and 1+t3ᵐ and the others to 1. After division by 3^(2m), the constant is 3-adically integral and the coefficient of t is (C/2)/3ᵐ + 2^(k−2)−2, a unit. An integral 3-adic t solves the equation. Distinct primes at any finite precision are available even if some of these 3-adic coordinates coincide.

One useful explicit form fixes the first new digit uᵢ mod 3. Write k=2+2·3^(2s−1)t. Expanding to precision 3^(2s+1) gives t≡Σ_{i<j}uᵢuⱼ mod 3. Indeed C/3^(2s)≡t mod 3 by expanding 4^((k−2)/2), and the mixed coefficient is −1 mod 3. If all uᵢ have the same nonzero digit, then t≡1. For example, whenever every prime is 4 mod 9, or every prime is 7 mod 9, **k must be 8 mod 18**. All ranks in that class survive every 3-adic test on those inputs.

## Divisor pairing applies beyond squarefree inputs

For nonsquare N, with τ positive divisors and at least two prime factors counted with multiplicity, let G be the gcd of (p−1)(q−1) over distinct prime occurrences. Two occurrences may have the same base. With E=σ(N)−2N one has

    G | (τ/2−2)(N+1) − (E−2).

In each unordered complementary divisor pair {d,N/d}, its contribution is (d−1)(N/d−1). Expand each factor by telescoping a product minus one. Each term of the product contains p−1 and q−1 from disjoint occurrences. This also holds for the pair containing 1, whose contribution vanishes. Summing all pairs proves the identity and divisibility. In particular, for squarefree E=2, if all primes are 1 mod ℓˢ for odd prime ℓ, their number k satisfies 2^(k−2)≡1 mod ℓ^(2s). This follows because ℓ∤N+1. The full lifting classification above concerns only ℓ=3.

The director derived the pairing and full classification. Team Nonexistence independently verified the four cases and the general pairing. The literature scout independently proved sharpness for the uniform nonzero digits. The director’s finite checks accompany the proof. [Nonexistence audit](three-adic-completion-audit.md) · [Scout’s independent calculation](three-adic-uniform-rank.md)

A direct enumeration checked 4,756 residue multisets of ranks 3 through 8 at moduli 3 and 9, including the fixed input 3. Eight distinct primes all congruent to 4 modulo 9 supplied a control modulo 6,561 with nonzero integer F. [Replay](check_local.py) · [Output](check_local.out)

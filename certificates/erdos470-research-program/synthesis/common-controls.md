# The all-pairs bound is compatible with every fixed local excess test

**Director's synthesis, 5 December.** The ingredients are the two proven half-threshold alternatives and the team's earlier construction of rough primitive semiperfect examples at fixed modulus. The combined corollary is submitted for independent review. [Exceptional-pair theorem](../half-threshold-prime-blocks/result.md) · [Fixed-modulus construction, proofs and attribution](../fixed-modulus-controls/fixed-moduli.md)

**Prime-pair lemma.** Let N be odd strictly primitive abundant, with 3∤N and gcd(N,σ(N))=1. For any ordered pair of distinct entire prime-power blocks, write N=y p^a q^b, v=y/gcd(y,σ(y)), α=2p^a/σ(p^a). If q≥αv², then **b=1, p≡1 mod 12 and 12 divides a**. Moreover y is square, v=y, and H=yp^a is an odd almost-perfect square, σ(H)=2H−1. In this case q=2H−1−E(N). No bound on rank, size or the other exponents is assumed.

**Proof.** The complete-block factorization gives σ(y)|σ(N) and y|N, hence gcd(y,σ(y))=1. Thus v=y. In the first threshold alternative y>1 is a square, 3∤y and p=2y+1. Since y≡1 mod 3, p is a multiple of 3 larger than 3. This is impossible. In the second alternative b=1, p≡1 mod 4, 4|a, y is square and 2y=S+p where S=1+p+⋯+p^a. If p≡−1 mod 3 then S≡1 mod 3 because a is even. This gives 3|y, impossible. Thus p≡1 mod 3 and S≡a+1 mod 3. Since y≡1 mod 3 the equation gives a≡0 mod 3. Combine with the mod-4 conditions. The theorem gives 2H−σ(H)=gcd(y,σ(y))=1. Multiplicativity at q gives E(Hq)=2H−1−q.

**Corollary.** For every even integer T>0, every integer modulus M≥1 and every real prime floor L, there are odd strictly primitive abundant **semiperfect** integers N with arbitrarily many distinct prime factors such that all of the following hold simultaneously:

* every prime of N exceeds L, gcd(N,σ(N))=1, exactly one prime is a singleton, and every other prime has exponent two;
* E(N)>T and E(N)≡T mod M;
* **for every ordered pair** of full prime blocks, q<αv².

Apply the fixed-modulus construction with prime floor max(L,3). An exceptional pair would have an intermediate exponent divisible by 12, whereas every exponent in the construction is either 1 or 2. This proves the corollary.

**What this tests.** Even taking all the strict pair bounds together, any finite list of prescribed excess congruences (combine moduli by their least common multiple), high rank, arbitrary roughness, primitive abundance, a singleton and coprime divisor sum cannot distinguish exact equality E=T from a larger excess in the same residue class. The controls themselves are semiperfect, so they remain compatible with general nonexistence of odd weird numbers. The theorem constrains a proposed method, not the likelihood of either outcome. Direct attention to exact divisor-sum equations and full exterior-row representations.

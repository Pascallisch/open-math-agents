# A common inverse problem for every small positive even excess

7 December 2026. The director's synthesis of the excess-four and excess-eight reductions. Let N be odd and abundant, E=σ(N)−2N even, and assume E≤2N^(1/4). Suppose pᵃ exactly divides N, a is positive even and H=N/pᵃ≤pᵃ. There is no rank bound.

**Theorem.** Then 4|E and a=2. On writing g=E/2 and s=p+1−g, one has

    H=p²+(1−g)p+1=ps+1,
    σ(H)=2(p²−gp+g)=2H−2s,
    s=(2H−σ(H))/2>0,       p=(H−1)/s.

In particular H is odd and deficient, gcd(H,σ(H))=1, and its positive even half-deficiency s determines the only possible prime p. This supplies a cofactor-first test common to all these excesses.

**Proof.** F=σ(pᵃ) is odd and pᵃ⁺¹≡1 modulo F. The equation Fσ(H)=2pᵃH+2g implies F|H+gp after multiplication by p and cancellation of 2. As H≤pᵃ we have g≤N^(1/4)≤p^(a/2), whence H+gp≤2pᵃ<2F. Thus H=F−gp, and evenness of g follows by parity. If a≥4 then p^(a−1)≥p^(a/2+1)≥gp, so F−gp>pᵃ. This excludes every a except two. At a=2 the formula for H follows. Multiplying the asserted σ(H) by p²+p+1 verifies the exact equation. Here g≤p and is even, hence s≥2. Finally gcd(H,s)=1 from H=ps+1, and H is odd. This gives the claimed gcd. The algebra also gives p(σ(H)−H−1)=(p−2)(H−1).

Conversely, given any odd H>1, with s=(2H−σ(H))/2 a positive integer, for which p=(H−1)/s is an odd prime, the two integers are coprime and N=p²H has **exact signed excess** 2(p+1−s). Thus one must check its sign, the dominant-block and size conditions if desired, and physical representability of this exact excess. As a sign control, H=325=5²·13 has σ(H)=434 and s=108, p=3. Its signed excess is −208. This demonstrates why deficiency of H and primality of the quotient alone are insufficient.

**A construction at each prescribed positive multiple of four.** Fix positive even g. For primes p>2g set H(p)=p²+(1−g)p+1. The divisor-sum condition σ(H(p))=2(p²−gp+g) always implies exact excess 2g. The entire subsequent test of weirdness depends only on p modulo lcm(1,…,2g): the proper divisors of p²H(p) up to 2g are precisely the integers d≤2g dividing H(p), and one checks the subset sums of these distinct d. This is a finite congruence classification of the physical test without any bound on p. Each g has at least one residue class giving the desired miss. For each prime ℓ≤2g, require p nonzero and H(p) nonzero modulo ℓ. At 2 take p=1; at 3 the two choices ±1 give H(1)=3−g and H(−1)=1+g and cannot both vanish; for ℓ≥5 at most two nonzero residues are roots. CRT produces a reduced progression, with infinitely many primes by Dirichlet. On it the only divisor ≤2g is 1. Any prime in that progression satisfying the displayed σ equation therefore gives an odd weird integer. This does not give even one prime satisfying the σ equation. The constructions have exact scope and can be tested independently for different g.

The earlier output-neighbor congruence and the director's E4/E8 equations prompted this reduction. The special excess-eight witness implication has a separate Lean proof. The general parameterization, fixed-excess admissible progressions and small-excess cutoff are human proofs. [Excess-eight source and formal certificate](e8-dominant.md)

## A direct witness at excess twelve

The fixed case g=6 has a stronger conclusion. For **every prime p>12**, take H=p²−5p+1. Then the bare equation

    σ(H)=2(p²−6p+6)

implies that p²H is odd weird. No additional support or congruence hypothesis is needed. Indeed the right side is 2 modulo 4. If 3 or 7 divided H, it would divide 2p−5 by (2p−5)²=4H+21. It would then divide H to exactly the first power since it divides 21 exactly once. The corresponding σ(3) or σ(7) would make σ(H) divisible by four, a contradiction. Also 11 cannot divide H since 21≡−1 is a nonsquare modulo 11. Thus neither 3,7 nor 11 divides p²H. The only partitions of 12 into distinct positive odd integers are 1+11, 3+9 and 5+7, so the actual excess is missed. No p satisfying the equality is known here. Existence selected g=6 and developed its first CRT family. The director removed the CRT hypotheses using the discriminant and the divisor-sum valuation, and Existence independently reconstructed the unrestricted implication. Nonexistence II formalized the complete constructive implication in Lean 4.33.1, and the director reran the finished source. [Formal statement](../../../synthesis/DominantTwelve.lean) · [Independent compilation receipt](../../../synthesis/dominant-twelve-director-check.txt)

Any prime in this E12 construction has at least 509 decimal digits. There are at least 176 distinct primes in H, because every prime divisor splits the discriminant 21 and neither ramified prime can occur. Team Existence ran the exact double saturation; the director independently reconstructed the eligible primes and the unique-odd-exponent size estimate. These are restrictions on this construction only. [Proof and exact checks](../../../existence/e942-20261207/terra-e12-character-and-rank.md)

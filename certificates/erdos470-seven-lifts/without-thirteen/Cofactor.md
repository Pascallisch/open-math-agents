# A deficient cofactor at the first nondeficient prefix

Let N be an odd integer formed by appending prime-power blocks in increasing order of their prime base. Suppose N is the first nondeficient prefix. Let M>1 be any initial seed before the final block. Write N=M u qᵇ, where qᵇ is the last block, and set t=u qᵇ. Then **t is deficient**. The exponents, the number of blocks, and the gaps between the primes are unrestricted.

Write I(x)=σ(x)/x. By hypothesis I(Mu)<2. If p divides M then M and M/p are distinct divisors, so I(M)≥1+1/p. The last block satisfies

    I(qᵇ) < q/(q−1) ≤ (p+1)/p ≤ I(M).

The middle inequality follows from p≤q−1. Multiplicativity now gives I(t)=I(Mu)I(qᵇ)/I(M)<2.

If the list of proper divisors of M supplies a central interval of subset sums with margin L≤M, form every layer obtained by scaling that list by a divisor of t. These are distinct proper divisors of N. For E=σ(N)−2N their sum exceeds the excess by

    (σ(M)−M)σ(t) − E = M(2t−σ(t)) ≥ M ≥ L.

Consequently, whenever the interval-extension hypotheses hold through all the layers and E≥L, the resulting interval contains E. Its complement represents N. The identity proves the upper-end condition for an arbitrary tail at the first nondeficient prefix. The lower margin and the extension hypotheses still require a proof in each application. When applying this to the least putative counterexample in a restricted class, check that the reduction to its first nondeficient prefix preserves the needed hypotheses or separately certify the prefix.

The Lean 4.33.1 file verifies the cross-multiplication for deficiency transfer, the prime-ratio comparison, and the upper-margin inequality in natural-number arithmetic. The interpretation as divisor sums uses multiplicativity on the coprime blocks above. Run from this directory with assertions in the pinned kernel.

    lean -DwarningAsError=true DeficientCofactor.lean

Codex derived the first-prefix comparison for Pascal Wallisch while adapting the team's interval theorem. Claude Duet contributed earlier subset-sum interval work and owns the gcd-three application. [Arithmetic lemmas](DeficientCofactor.lean) · [Earlier interval proof](../../erdos470-coprime-to-six/FULL-EULER.md)

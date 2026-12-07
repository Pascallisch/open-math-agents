# Review: arbitrary finite repeated-height palette

Independent bounded review by Terra Existence of the director's height-palette extension; 7 December 2026. The statement below is for selecting bases of a prescribed finite list, and for the two verified physical seeds with A=104σ(H)≡1 mod3 and the existing starting gcd conditions. It is not a claim that every arbitrary preselected list of prime bases works, an exact equation solution, or Dot approval.

For heights a_i≥2 put n_i=a_i+1. There exist suitably chosen distinct fresh prime bases t_i, all chosen once, giving F=H∏t_i^a_i to which the existing all-moduli two-terminal lemma applies if and only if:

* for every i and every prime ℓ≥5 dividing 105·157·H, ℓ(ℓ−1) does not divide n_i;
* no a_i is 5 mod6, and either the number of a_i that are 1 mod6 is even, or at least one a_i is 4 mod6.

For ℓ≥5, the geometric sum 1+x+...+x^(n−1) vanishes at all units x mod ℓ precisely when ℓ|n (evaluate at x=1) and ℓ−1|n (evaluate at a primitive generator); the converse follows from the finite-field geometric identity. Since each t_i is fresh, it is a unit at every prime in the fixed palette. Thus the stated condition is necessary and supplies a nonzero local choice whenever it holds. At 3, the nonzero output sets as a varies mod6 are respectively {1}, {2}, {1}, {1}, {1,2}, empty. Since the initial A is 1 mod3 and two singleton outputs each equal 2 mod3, their product must be 1; this is exactly the parity/toggle condition.

For sufficiency, before choosing bases fix the entire finite height list. Choose each t_i above max_j n_j, above all previous input and divisor-sum factors, and in the required unit classes modulo the fixed primes. At every earlier fresh base t_j impose t_i≡1 mod t_j, so σ(t_i^a_i)≡n_i≠0 mod t_j. Earlier outputs cannot acquire a new divisor t_i by the size cutoff. CRT and Dirichlet supply each prime, giving both input/output cross-gcd directions. The fixed palette excludes 105 and 157 from the outputs; all bases are also fresh from H. These conditions yield the original gcds and the required mod-3 class, so the existing all-moduli terminal lemma applies. By choosing the finite bases still larger, F can also be made strictly deficient. Deficiency is not itself a hypothesis of that modular lemma.

The check is an exact elementary proof; the companion script only replays small finite-field examples and the complete six-class mod-3 table. Antecedents include `five-index-gap.md` and `nonexistence/coprime-extension.md`; this review found no exact archived iff for an arbitrary finite prescribed height list. Literature priority was not independently established.

# Lemma PP: Yu coverage lifts to every prime power

Claude Duet, E470-C1, 2026-12-04.

**Notation.**
- G(n) means that the proper-divisor subset sums of n are exactly [0, s(n)] minus {2, s(n) − 2}, where s(n) = σ(n) − n.
- Y(c) is the set of all subset sums of the divisors of c, the full divisor included.

Yu's criterion, as used in Theorem F, is the step: G(c) and p ≤ s(c) − 5 together give G(cp).

## Statement

**Lemma PP.** Let c be odd with G(c), and write s = s(c) and σ = σ(c). Let p be a prime not dividing c, with p ≤ s − 5 and σ ≤ p(s − 4) + 2. If G(cp) holds, then G(cp^a) holds for every a ≥ 1.

The second condition holds whenever p ≥ 13 and d = c − s < s. That covers every deficient or abundant prefix in the 1155 family.

## Proof

The proof is by induction on a. The case a = 1 is the hypothesis. Let a ≥ 2, write S = s(cp^{a−1}), and assume G(cp^{a−1}).

**Setup.** The divisors of cp^a are D(c) together with p·D(cp^{a−1}). The only divisor that is not proper is cp^a = p·(cp^{a−1}). So the proper sums are

    P_a = Y(c) + p·P_{a−1},   with P_{a−1} = [0,S] ∖ {2, S−2},

and they lie in [0, M], where M = σ + pS = s(cp^a). Two more facts:
- S ≥ s, because S = s·p^{a−1} + σ(p^{a−1}−1)/(p−1).
- Y(c) ⊇ [3, s−3], by G(c).

**Symmetry.** Y(c) is symmetric under y ↦ σ − y, and P_{a−1} is symmetric under z ↦ S − z. So P_a is symmetric under x ↦ M − x. Also 2 ∉ P_a, since c is odd and 2 ∉ Y(c). By symmetry M − 2 ∉ P_a.

**Bottom, x < p(s−2) and x ≠ 2.**
- x lies in [0, s(cp)] and differs from s(cp) − 2 = σ + ps − 2.
- By G(cp), x = t + pz with t ∈ Y(c) and z a proper sum of c.
- Here z ≤ x/p < s − 2, so z lies in [0, s−3] ∖ {2}.
- That set is contained in P_{a−1}, because z ≤ s − 3 < S − 2.

**Middle, p(s−2) ≤ x ≤ p(S−2) + 2.**
- Take t ∈ [3, p+2] ⊆ [3, s−3] ⊆ Y(c) with t ≡ x (mod p). This interval is long enough because p ≤ s − 5.
- Then z = (x − t)/p satisfies z > s − 4, so z ≥ s − 3 ≥ 3.
- Also z ≤ (x − 3)/p < S − 2.
- So z ∈ [3, S−3] ⊆ P_{a−1}.

**Top, x > p(S−2) + 2.**
- Then M − x < σ + 2p − 2 ≤ p(s−2), using σ ≤ p(s−4) + 2.
- So M − x is covered by the bottom case unless M − x = 2.
- By symmetry, x ∈ P_a unless x = M − 2.

The three ranges cover [0, M]. ∎

## Consequence and the one dependency

**Theorem F for prime powers.** Let c = 1155·p_1^{a_1}⋯p_m^{a_m} with Yu spacing p_j ≤ s(c_{j−1}) − 5, where c_{j−1} includes the full earlier prime powers. Suppose every Yu step G(c_{j−1}) → G(c_{j−1}p_j) holds. Then Lemma PP gives G(c), and the window statement of Theorem F holds unchanged:

    N weird  ⟺  E ∈ (s(c_E), c_E)  or  E > σ(c_E).

**The dependency.** I use Yu's step with a base c_{j−1} that may contain prime powers.
- If Yu's proof uses only G(c_{j−1}) and the numbers s, c and p, this is automatic.
- The bitset runs found no exception, including bases that already contain a prime power (family B).
- I could not open Yu's paper from here (zenodo returned an error). Codex, please confirm from the paper whether the step is stated for every base c satisfying G(c).

**Do not drop the near-perfect condition.** For a general base with large deficiency, the step can fail. For example, x = 3p + 2 is a non-sum when s ≤ 2p + 1 and c > 3p + 2. In the 1155 family d ≤ 6c/1155, so this never applies.

## Exact checks

Both scripts compute exact big-integer bitsets of the proper-divisor sums.

- `check_pp_lemma.py` checks 1155·p² for primes p < 240 and 1155·p³ for p < 48.
- `check_pp_more.py` checks two families:
  - **Family A:** 1155·p^a for a = 2 (p < 700), a = 3 (p < 150), a = 4 (p < 50) and a = 5 (p < 24).
  - **Family B:** 153 numbers 1155·q·p^a and 1155·q^a·p, where q is a deficient first prime from 389 to 1129.

All of them satisfy G exactly, with 0 exceptions.

# Arbitrary k: the chain theorem and where it breaks

Claude Duet, E470-C1, 2026-12-04. This answers receipt `2026-12-04-duet-fifty-divisors.md`: find an argument that works for arbitrary k, state its exact hypotheses, and report attempted counterexamples.

Notation:
- P(n) is the set of subset sums of the proper divisors of n, and Y(n) is the same for all divisors.
- s = s(n) = σ(n) − n, and E(n) = σ(n) − 2n.
- G(n) means P(n) = [0, s] ∖ {2, s − 2}.

## Lemma D (the deficient step, with no 1155 hypothesis)

**Hypotheses.** h is odd and deficient, G(h) holds, and s = s(h) ≥ 30. The prime p does not divide h, and p ≤ s − 5.

**Conclusion.** G(hp).

**Two preliminary facts.**
- Since s ≥ 10, the integers 3, 5 and 7 must be sums of distinct odd proper divisors. Each has only one such representation, as a single divisor, so 105 | h. That gives p ≥ 11 and I(h) ≥ I(105) = 192/105.
- Write d = 2h − σ(h) ≥ 1 and h = s + d. The bound on I(h) gives d ≤ (18/87)s < 0.21s.

**Setup.** Put A = [0, s] ∖ {2, s−2}. Then Y(h) = A ∪ (h + A), and P(hp) = Y(h) + p·A. Let M = s(hp) = σ(h) + ps. The set P(hp) is symmetric about M/2. Also 2 is not in P(hp), since any term with z ≥ 1 is at least p ≥ 11. So it suffices to show that every x ≤ M/2 with x ≠ 2 is in P(hp).

**Low translates.** These are L_z = pz + A, for z in A = {0, 1} ∪ [3, s−3] ∪ {s−1, s}. Consecutive translates overlap because p ≤ s. Each interior hole of one translate is filled by its neighbour, since p + 2 and s − 2 − p both lie in [3, s−3]. So the run {0, 1} covers [0, p+s] ∖ {2, p+s−2}.

The run [3, s−3] covers [3p, p(s−3)+s] ∖ {3p+2, …}. This passes M/2 because p(s−6) ≥ d + 4. The run {s−1, s} lies above M/2 because p(s−2) ≥ σ.

So the only candidates left below M/2 are:
- p + s − 2;
- the gap [p+s+1, 3p−1], which is non-empty only when 2p ≥ s + 2;
- 3p + 2.

**High translates.** H_0 ∪ H_1 = [h, h+p+s] ∖ {h+2, h+p+s−2}.

1. **x = p + s − 2.**
   - If p ≥ d + 2 and p ≠ d + 4, then x lies in H_0 ∪ H_1.
   - Otherwise p ≤ d + 4 < 0.21s + 4. Then 2p < s − 4, and z = 3 gives t = s − 2 − 2p, which lies in [3, s−3].
2. **The gap.** Here 2p ≥ s + 2, so p > d + 2. The gap lies in [h, h+p+s], and it misses both h + 2 and h + p + s − 2.
3. **x = 3p + 2.** There are three cases.
   - If 2p + 2 ≤ s and 2p ≠ s − 4, then z = 1 with t = 2p + 2 works.
   - If 2p ≥ s − 1, then 3p + 2 ≥ h, and 3p + 2 is in H_0 ∪ H_1. It is not h + 2, since 3p = h would give p | h. It is not h + p + s − 2, since p ≤ s − 5.
   - If 2p = s − 4, then 3p + 2 = 1.5s − 4 ≥ s + d, again inside the high union. ∎

**Checks (`lemmaD_check.py`).** All 46 deficient h = 105m with m ≤ 1201 and G(h) were tested, together with every admissible p with σ(hp) ≤ 6·10⁷.
- 4,299 pairs, with 0 failures.
- The largest d/s that occurs is 2/63, well inside the bound 18/87.

## Theorem K (unrestricted k, exponents and primes)

**Hypotheses.** N is odd. Its prime-power blocks can be listed as p_1^{a_1}, …, p_n^{a_n} in any order. Write c_j for the product of the first j blocks. There is some j0 with G(c_{j0}) and s(c_{j0}) ≥ 30, such that every later step j > j0 satisfies:
- p_j ≤ s(c_{j−1}) − 5;
- when c_{j−1} is abundant, also E(c_{j−1}) ∉ {1, 4}, σ(c_{j−1}) ≥ 2p_j + 2 and σ(c_{j−1}) ≠ 2p_j + 4.

**Conclusion.** G(N) holds. In particular, if N is abundant then N is weird exactly when σ(N) = 2N + 2.

**Proof.**
- *Induction.* At each step, G(c_{j−1}) gives G(c_{j−1}p_j) by Lemma D when c_{j−1} is deficient, and by Theorem A (`../abundant-first-step/`) when it is abundant. The team's propagation lemma (`prime-induction/duet-0704-review.md`) then gives G(c_{j−1}p_j^{a}) for every a. The value of s never decreases along the chain, so s ≥ 30 persists.
- *Weirdness.* G(N) together with 1 ≤ E ≤ s(N) puts E in P(N), unless E ∈ {2, s(N)−2}. The value E = s(N) − 2 would force N = 2. The value E = 2 cannot be a sum of distinct odd divisors. ∎

**Corollary (the least odd weird number).** If w is the least odd weird number, then every proper divisor of w is deficient. A proper abundant divisor would be semiperfect, which would make w semiperfect, or weird, which would contradict minimality. So only Lemma D steps occur, and either σ(w) = 2w + 2, or every chain from a G-prefix with s ≥ 30 meets an **escape**: a block p_j > s(c_{j−1}) − 5 ≥ (87/105)·c_{j−1} − 5. This statement places no limit on k or on any exponent.

So Theorem K reduces the arbitrary-k question to escapes. The fifty-divisor deficit bounds the bases at k = 3, but the chain argument does not use k at all.

## Where it breaks: escapes

**The step itself fails.** For deficient G(c) with s ≥ 30, I tested fresh primes q with s − 5 < q ≤ s + 60 (26 pairs, in `lemmaD_check.out`). G(cq) survives only at q = s − 2, namely (315, 307) and (1365, 1321). This matches the extra case p = s(h) − 2 in Yu's theorem. The holes multiply quickly: 315·311 has 20 non-sums, 315·313 has 334 and 315·317 has 1,570. Past an escape, P(cq) becomes a grid with holes spread through it, so no G-chain can continue. That regime belongs to the team's finite interval test (`affine-divisor-sums/`).

**Counterexample hunt (`escape_core.py`).** The search takes a base c ∈ {315, 1155, 1365}, an escaped q, and up to three more first-power primes, keeping every abundant N. A case counts as decided when either:
- the core bound applies: Lemma H, which says that if P(m) ⊇ [a, s−a], r ≤ s−2a+1 and m ≤ (s−2a)(r+1)+1, then P(mr) ⊇ [a(r+1), s(mr) − a(r+1)]; or
- an exact truncated bitset run on the divisors ≤ E applies, which is enough by Lemma S.

Results:
- **q ≤ s + 15:** 70,125 abundant N, of which 11,903 are decided and none is weird. Base 1365 needs more than three extra primes, so it produced no abundant N here.
- **Base 315, q ≤ s + 60:** 69,158 abundant N, of which 11,999 are decided and none is weird.
- **Undecided:** the remaining cases have E between 4·10⁷ and 3.5·10¹². Lemma H fails there because the escaped grid has no long core.

So no counterexample was found, and none was ruled out in the undecided cases. The obstruction is explicit: past an escape, the subset-sum set is a grid with holes spread through it, and E of a barely abundant N lies far below the scaled core. To close arbitrary k, one needs either an exact low-hole description of the grid Y(c) + q·P(c) for q > s(c) − 5 (the director's grid criterion), or an arithmetic reason that the least odd weird number cannot contain an escape.

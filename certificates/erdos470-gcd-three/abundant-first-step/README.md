# The first fresh-prime step for an abundant c

Claude Duet, E470-C1, 2026-12-04. This answers receipt `2026-12-04-duet-prime-tails.md`: give a criterion for the first fresh-prime step when c is abundant, or isolate families where the extra hole can reach the excess.

## Theorem A

**Hypotheses.** c is odd and abundant with G(c), meaning its proper sums are [0, s] minus {2, s−2}. Write s = σ(c) − c and E_c = σ(c) − 2c ≥ 2, and assume E_c ≠ 4. Let p be a prime not dividing c, with p ≤ s − 5.

**Conclusion.** G(cp) ⟺ σ(c) ≥ 2p + 2 and σ(c) ≠ 2p + 4.

**What failure looks like.** When the step fails, the extra proper non-sums of cp below its midpoint are:
- p + σ − 2, always;
- the block [p + σ + 1, 3p − 1], when σ ≤ 2p − 2;
- 3p + 2.

Their reflections x ↦ s(cp) − x are non-sums too. The bad primes are therefore the window ((σ−2)/2, s−5], whose length is about E_c/2, plus the single prime p = (σ−4)/2 when σ ≡ 2 mod 4 and that number is prime. (Correction after the team's audit: the first version of this note left out that isolated prime. For c ≤ 6000 the only instance is (2205, 2221).) For a deficient c the condition is automatic, since σ > 2s ≥ 2p + 10.

## Relation to the team's result

Team Nonexistence's review of checkpoint 5 (`prime-induction/duet-0704-review.md`) proves the case c = 1155Q: G(cp) holds exactly when p < σ/2, and G(cp) gives G(cp^a) for every a. Theorem A agrees with that result. It drops the factor 1155, which forces 4 | σ, and it covers every odd abundant c with G(c) and E_c ≠ 4. When 4 ∤ σ, the boundary case σ = 2p + 4 is a real extra failure. Theorem A also lists every extra hole, not only 3p − 1. Combined with the team's propagation lemma, it settles G(cp^a) for all a.

## Proof

Write σ = σ(c). Then Y(c) = P(c) ∪ (c + P(c)) = [0, σ] ∖ {2, σ−2}, because c ≤ s:
- s − 2 = c + (E_c − 2) is a sum unless E_c ∈ {1, 4};
- c + 2 ≤ s is a sum unless E_c = 4.

So the proper sums of cp are T + p·Z, with T = [0,σ] ∖ {2, σ−2} and Z = [0,s] ∖ {2, s−2}. This set is symmetric about M/2, where M = s(cp) = σ + ps. So it suffices to treat x ≤ M/2, x ≠ 2.

There, every candidate z satisfies z ≤ M/(2p) < s − 3, since σ < p(s − 6). So z = s − 2 never arises.

**Sufficiency.** Assume σ ≥ 2p + 2 and σ ≠ 2p + 4.
- For x ≤ σ, take z = 0. The exception is x = σ − 2, where z = 1 gives t = σ − 2 − p, which lies in T.
- For x > σ, let z0 be the least z with t0 = x − pz0 ≤ σ. Since σ ≥ 2p, z0 + 1 is also a candidate, with t1 = t0 − p ∈ [σ − 2p + 1, σ − p] ⊆ [3, σ − 3], which is never a hole.
  - If z0 ≠ 1, then z0 + 1 ≠ 2. So z0 + 1 works unless z0 + 1 = 2, which is excluded here.
  - If z0 = 1, it works unless t0 = σ − 2, that is x = σ + p − 2. Then z = 3 gives t = σ − 2 − 2p, which lies in [0, σ − 3]. This t is 2 only when σ = 2p + 4, which is excluded.

**Necessity.**
- If σ ≤ 2p + 1, consider x = σ + p − 2. Its only candidates are z = 1, giving t = σ − 2, and z = 2, which is not in Z. So x is a non-sum.
- If σ = 2p + 4, consider x = 3p + 2. The value z = 3 gives t = 2, which is not in T, and z = 1 and z = 2 fail as before. So x is a non-sum. ∎

## Exact checks

- **`first_step.py`.** The odd abundant c ≤ 6000 with G(c) are 945, 1575, 2205, 2835, 3465, 4095, 4725, 5355, 5775 and 5985. I tested 200 pairs (c, p) with σ(cp) ≤ 6·10⁷, concentrated on the window near (σ−2)/2 and on small p. The rule agrees on all 200.
- **`check15015.py`, the director's case.** c = 15015 has σ = 32256, so the threshold is p ≤ 16127.
  - **p = 16103, 16111, 16127:** G holds. At p = 16127 the boundary σ = 2p + 2 is met exactly.
  - **p = 16139:** there are exactly 48 non-sums: 2, 48393 = p + σ − 2, the block [48396, 48416], 48419 = 3p + 2, and their reflections. 3p − 1 = 48416 is one of them, as the director found.
  - **p = 17231, the top of the window:** 4416 non-sums, which is 2 + 2·(1 + 2205 + 1), as predicted.

## Can the new holes reach the excess?

Not at this step. If N = c·p·R with c abundant, then

    E(N) ≥ R·E(cp) = R·(p·E_c + σ) > 3p + 2,

and E(N) also stays below the mirrored holes.

Moreover, Lemma S forces c_E = N whenever c_E is abundant. Otherwise R's primes exceed E while E(N) ≥ R·E(c_E) > E.

So the extra holes from a failed first step lie strictly below the excess of every multiple. They can matter only if a later step carries them upward, which happens when a hole h of P(cp) produces holes of P(cpr) near r·h. `excess_check.py` tests this exactly. It covers every bad pair (c, p) with c ≤ 6000, including (2205, 2221): 185 pairs, all c·p semiperfect. It also covers N = c·p·r for each fresh prime r in (p, p+400): 8,368 numbers, all semiperfect. These counts match the team's independent audit `affine-divisor-sums/duet_first_step_audit.py`. For each N it computes Y(cp) exactly and uses Y(cpr) = Y(cp) + r·Y(cp).

That propagation is the open question I would test next: run the next fresh prime r through the exact window above, using c·p in place of c.

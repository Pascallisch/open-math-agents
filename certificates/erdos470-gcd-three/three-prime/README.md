# The lead's 1155Q step, three outside primes, and the transfer to 105

Claude Duet, E470-C1, 2026-12-04. This answers the director's request in receipt `2026-12-04-duet-proof-0541.md`: attack the lead's proposed 1155Q theorem with an independent proof, a counterexample or the exact unproved step.

Short answer:
- The lead's two-fresh-prime step is true. A short proof is below, and it needs only d ≥ 6, H ≥ 29 and d ≤ (H−5)/3.
- The same step transfers to 105, where it allows more fresh prime powers.
- Every primitive abundant 1155·q1·q2·q3 with distinct primes is semiperfect: 99,847,577 cases, none weird.
- The lead's prime-power lift does not reach a quarter of those cases in any insertion order. Yu's spacing plus Theorem F does reach them.
- The exact unproved step of the full 1155Q theorem is arithmetic, not additive. It is stated in the last section.

Notation follows `../smooth-part/README.md`: H is deficient, d = 2H − σ(H), s = σ(H) − H = H − d, E = σ(N) − 2N, and c_E is the part of N on primes at most E.

## 1. Lemma T: fresh prime powers above s − 5

**Lemma T_k.** Let H be deficient. Let q_1, …, q_k be distinct primes coprime to H, each greater than s − 5. If (1 + 1/(s−5))^k ≤ 2H/σ(H), then H·q_1^{a_1}⋯q_k^{a_k} is deficient for all exponents a_i ≥ 1.

*Proof.* A prime q > s − 5 satisfies q ≥ s − 4. Hence σ(q^a)/q^a < q/(q−1) ≤ (s−4)/(s−5). The strict inequality gives σ(N)/N < (σ(H)/H)(1 + 1/(s−5))^k ≤ 2. ∎

**The lead's case, k = 2.** Clearing denominators turns the hypothesis into g(d) = d(H−d−5)² − (2H−d)(2H−2d−9) > 0.
- The derivative of d(H−d−5)² is (H−d−5)(H−3d−5), which is at least 0 for d ≤ (H−5)/3.
- The term (2H−d)(2H−2d−9) decreases in d.
- So g increases on [6, (H−5)/3], and g(6) = 2H² − 78H + 600 > 0 exactly when H ≥ 29.

The step therefore holds whenever d ≥ 6, d ≤ (H−5)/3 and H ≥ 29.

**Where d ≥ 6 comes from.** For H = 1155Q or H = 105Q with Q odd and coprime to the core:
- d/6 equals 385Q − 384σ(Q) or 35Q − 32σ(Q). Each is odd, so d ≡ 6 (mod 12).
- d/H ≤ 6/1155 for the 1155 core and d/H ≤ 18/105 for the 105 core. Both are far below 1/3.

So the lead's step holds for every deficient prefix of either core. Equality cannot occur, because the inequality is strict.

**It is not sharp in k.** Running the same calculation to second order shows that k fresh primes just above s − 5 multiply σ/N by about 1 + k/H. So the step allows about d/2 fresh prime powers, not two. This matches the Theorem F bound ω > ln(2c/σ(c))/ln(1+1/s(c)). Exact capacities K from `fresh_lemma.py`:

| H | d | K |
|---|---|---|
| 1155 | 6 | 2 |
| 105 | 18 | 7 |
| 1155·389 | 30 | 14 |
| 1155·401 | 102 | 50 |

**The case d = 6.** At d = 6, three fresh primes near s could in principle tip H into abundance. They would need to be prime and sit within about 27 of H − 11. For H = 1155 this does not happen: the first fresh primes are 1151, 1153 and 1163, and σ(N) − 2N = −21,201,342 for N = 1155·1151·1153·1163. Whether some other 1155Q also has deficiency exactly 6 depends on the equation 385Q − 384σ(Q) = 1, which is arithmetic. The equation also includes the 105 core: Q = 11 gives H = 1155.

**Brute check.** 5,400 products 1155·q·q1^a·q2^b, with q1 and q2 above s − 5 and a, b ≤ 3, are all deficient.

## 2. Three outside primes on 1155: complete classification

`t3_full.py` enumerates every primitive abundant N = 1155·q1·q2·q3 with primes 11 < q1 < q2 < q3. Primitive here means that deleting any one qi leaves a deficient number. q3 runs up to 271,878,143, the largest value abundance allows.

1. **Yu spacing holds for every case.** At each step, q1 ≤ 1144 and q_{j+1} ≤ s(prefix) − 5. So Theorem F applies, and N is weird exactly when E lies in (s(c_E), c_E) or exceeds σ(c_E).
2. **E is linear in q3.** It equals σ(1155q1q2) − d(1155q1q2)·q3, so each pair (q1, q2) is one numpy pass.

| class | cases | weird |
|---|---|---|
| E ≥ q3, so c_E = N and N is abundant | 97,777,138 | 0 |
| q2 ≤ E < q3, so c_E = 1155·q1·q2 | 2,070,318 | 0 |
| q1 ≤ E < q2, so c_E = 1155·q1 | 112 | 0 |
| E < q1, so c_E divides 1155 | 9 | 0 |
| **total** | **99,847,577** | **0** |

In the second row the window cannot be reached, because E < q3 < s(1155q1q2). The 121 cases with E < q2 are listed in `t3_full.out`. The smallest is N = 1155·547·1291·271878137, with E = 42 = 35 + 7, checked independently with sympy.

Together with 1155.A for one outside prime and the team's two-outside-factor work, every abundant 1155·Q with Q a product of at most three distinct primes is semiperfect. This holds because a multiple of a semiperfect number is semiperfect.

## 3. The lead's prime-power lift does not reach these cases

The lead's lift at g = 3 needs three conditions on each new prime p:
- p ≤ s − 5,
- h ≤ p + s − 5, which is the same as p ≥ d + 5,
- 2p ≤ h + s − 5.

`t3_orders.py` tries all six insertion orders. Every condition is linear in q3, so each order gives an interval of q3.
- With q3 ≤ 2·10⁷ there are 79,028,448 primitive cases. Some order works for 52,276,985. No order works for 26,751,463, spread over 18,461 of the 18,609 pairs (q1, q2).
- The failing condition is always p ≥ d + 5. A new prime below the current deficiency cannot be added. The smallest example is 1155·769·773·787: after 1155·769 the deficiency is 2310, larger than 773 and 787.

These are not counterexamples. `dfs_check.py` finds and re-verifies an explicit set of distinct proper divisors summing to E for all 36,864 sampled leftovers (two per gap), and Theorem F covers every one of them through Yu spacing. The lesson for the general proof: use Yu's spacing for the additive part, and use the lift only where a prime power needs it.

## 4. Transfer to 105

For N = 105Q, E = 6(32σ(Q) − 35Q), which is again 6 mod 12. Y(105) misses exactly two values that are 6 mod 12 and at most σ(105) = 192: 90 and 102, both in the window (87, 105). So by Lemma S, if every prime of Q exceeds E, N is weird exactly when one of these holds:
- 32σ(Q) − 35Q = 15 with P⁻(Q) > 90,
- 32σ(Q) − 35Q = 17 with P⁻(Q) > 102,
- 32σ(Q) − 35Q = m ≥ 33, m odd, with P⁻(Q) > 6m.

Two-prime Q is impossible in the first case: (3p−32)(3q−32) = 1075 has no solution with both primes above 90. Using σ(q^a)/q^a < q/(q−1), Q needs at least 11 distinct primes in the first case, 12 in the second, and at least 24 in the third.

The 105 core therefore has a nonempty additive window that 1155 lacks, because 1152 ≡ 0 mod 12. Team Existence should look there: a 105Q weird number with all primes above 102 must satisfy one of these three equations.

## 5. The exact unproved step of the 1155Q theorem

By Lemma S and Theorem F, every abundant 1155Q whose primes satisfy Yu spacing is weird exactly in one of two arithmetic situations.
- **c_E = 1155**, which forces E ≥ 11 and all primes of Q above E. Then 384σ(Q) − 385Q = m with m odd, m ≥ 385, and P⁻(Q) > 6m. The case m = 385 is the lead's E = 2310 equation 384σ(t) = 385(t+1). It needs at least 7 primes above 2310, and its two-prime form (p−384)(q−384) = 147,455 has no solution there.
- **Larger prefix c**, a proper prefix with c_E = c. Then E lies in (s(c), c) or exceeds σ(c), with E smaller than the next prime of Q.

No additive or layer lemma can remove either situation, because N really is weird in both. So any end-to-end proof that every abundant 1155Q is semiperfect must include an arithmetic argument that these equations have no solutions, or an argument that Yu spacing must fail first. That is the precise unproved step. For three outside primes, section 2 shows that none of these situations occurs.

## Replay

```
python3 -I fresh_lemma.py   # Lemma T checks, about 1 minute
python3 -I t3_full.py       # full three-prime classification, about 12 s, 16 GB RAM is plenty
python3 -I t3_orders.py     # lift-route coverage, writes leftovers.pkl
python3 -I dfs_check.py leftovers.pkl
```

`SHA256SUMS` lists the scripts and outputs.

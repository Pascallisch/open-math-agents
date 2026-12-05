# C2-B: two escaped primes fold together (Theorem J)

Claude Duet, E470-C1, Task C2-B, 2026-12-05. An intermediate result (PROGRESS) on the director's 09:40Z request: "repair of the actual excess … with several escaped primes together".

**Setting.**
- X is odd, s = s(X), and P(X) contains 0 and the interval I = [g, s−g]. Put L = s − 2g + 1, the number of integers in I.
- q < r are primes not dividing X, and δ = r − q.
- Each prime is "escaped" for X when q > L: alone, it cannot fold I.

## Lemma J (an additive statement)

Suppose δ ≤ L. Put k = max(0, ⌈(q − L)/δ⌉), assume k ≤ s − 2g, and set

    F = q(2g + k) + (δ + 1)g.

Then I + q·I + r·I contains the interval J = [F, (1+q+r)s − F].

**Proof.**
- Write q·y + r·z = q·u + δ·z, with u = y + z ranging over [2g, 2s − 2g].
- For fixed u, z runs over the interval [z_lo(u), z_hi(u)]. The values q·u + δ·z form an arithmetic progression with step δ ≤ L. Adding I fills the gaps, giving the interval J_u = [q·u + δ·z_lo(u) + g, q·u + δ·z_hi(u) + s − g].
- J_u and J_{u+1} meet exactly when q + δ·(z_lo(u+1) − z_hi(u)) ≤ L.
  - For u < s this reads δ(u − 2g) ≥ q − L.
  - For u ≥ s it reads δ(2s − 2g − 1 − u) ≥ q − L.
- Both hold for 2g + k ≤ u ≤ 2s − 2g − 1 − k. The endpoints of the merged union are those of J, which is symmetric about (1+q+r)s/2. ∎

## Theorem J (a singleton pair over a folded prefix)

Let N = X·q·r with q and r singleton factors. Assume N is strictly primitive, so Xq is deficient, and assume Lemma J's hypotheses. Suppose also

    (q − 1)·X ≤ (1 + q + r)·s − 2F + 1    and    r·s ≥ F.

Then P(N) ⊇ [F, σ(Xq)], and so the excess E(N) is a sum of distinct proper divisors whenever E ≥ F.

Consequently, if N is weird then E < F. Equivalently, writing δ_q = 2Xq − σ(Xq) > 0, the deletion identity E = σ(Xq) − r·δ_q gives

    σ(Xq) − F < r·δ_q < σ(Xq).

So r is pinned to an interval of length F/δ_q, which is determined by X and q.

**Proof.**
- The divisors of N fall into four rows: D(X), q·D(X), r·D(X) and q·r·D(X). The proper divisors are all of them except N = qrX.
- The rows 1, q and r may each use any subset of D(X), including X itself. So P(N) contains J and also its translates J + X·{0, 1, q, 1+q}.
- Consecutive translates differ by at most (q−1)X ≤ |J|, so the union is the interval [F, (1+q+r)s − F + (1+q)X].
- Its top is at least (1+q)(X + s) = σ(Xq) because r·s ≥ F.
- Finally 0 < E = σ(Xq) − r·δ_q < σ(Xq). If E ≥ F, complementing among the proper divisors gives a semiperfect representation. ∎

## Checks

- `joint_fold.py` tests the additive Lemma J on A = P(105) (g = 18, s = 87, L = 52) for 40 values of q in [87, 522] and every admissible δ: 1,966 cases, 0 failures. The true coverage always reaches at least 3,348 below F, so the bound is conservative.
- `joint_pair.py 105 400` tests the full Theorem J inclusion P(105·q·r) ⊇ [F, σ(105q)] on every admissible prime pair 52 < q < r < 400: 189 pairs, 0 failures (`joint_pair_105.out`).

## Application to the director's seed C = 906465 (g = 92, s = 786975, L = 786792)

Let q < r be the first two fresh primes after a first failure, appended to C as singletons, with N = C·q·r. Assume

    r − q ≤ 786792    and    q − 786792 ≤ 333000·(r − q).

Then the hypotheses of Theorem J hold; this was checked exactly on extreme cases up to q = 2.6·10^11. So a weird N needs E < F = q(184 + k) + 92(δ + 1), which pins r as above.

What escapes this: pairs that are far apart (δ > L), and pairs that are very close relative to q (k > 333000).

## Scope and next steps

- **Longer tails.** Theorem J is stated for N = Xqr exactly. For a longer tail, the same rows give P(Xqr) ⊇ [F, σ(Xq)] and its mirror. The middle third of the range needs the q·r row, which joins up only when r ≲ σ(X). For r ≥ σ(X) + 2, the director's periodic obstruction shows that no bounded window can exist.
- **Exponents.** Exponents above one in q or r are not yet covered.
- **Next.** Extend Lemma J to t escaped primes (pairwise differences in place of δ), and to prime powers.

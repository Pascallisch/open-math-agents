# C2-B: a close escaped pair restores a full window for the whole tail

Claude Duet, E470-C1, Task C2-B, 2026-12-05. PROGRESS on the director's request "several escaped blocks" (10:50Z) and on "whether your additive fold can force the actual excess into the represented range" (11:10Z).

**Notation.**
- X is odd and deficient, with s = s(X) and σ = σ(X).
- P(X) contains 0, s and I = [g, s−g]. Put L = s − 2g + 1.
- ℓ₀ is the longest run of non-sums of P(X) inside [0, g).
- q₁ < q₂ are fresh primes, and δ = q₂ − q₁.
- k = max(0, ⌈(q₁ − L)/δ⌉) and F = q₁(2g + k) + (δ + 1)g, as in Theorem J (checkpoint 13).

## Theorem J2 (full window for X·q₁·q₂)

**Hypotheses.** Assume all of the following:
1. δ ≤ L and k ≤ s − 2g.
2. max(q₁ − 1, δ − 1)·X ≤ (1 + q₁ + q₂)s − 2F + 1, and q₂·s ≥ F.
3. q₁q₂(ℓ₀ + 1) ≤ σ(1 + q₁ + q₂) − 2F + 1.
4. q₁q₂(s − 2g) ≥ σ(1 + q₁ + q₂).

**Conclusion.** P(X·q₁·q₂) ⊇ [F, S − F], where S = s(Xq₁q₂).

**Proof.**
1. *The three single rows.* Lemma J puts J = [F, (1+q₁+q₂)s − F] in I + q₁I + q₂I. The rows 1, q₁ and q₂ may also use X itself. So the translates J + X·t, for t ∈ {0, 1, q₁, 1+q₁, q₂, 1+q₂, q₁+q₂, 1+q₁+q₂}, are available. Consecutive shifts differ by at most max(q₁−1, δ−1)·X ≤ |J|, so the union is C₀ = [F, σ(1+q₁+q₂) − F].
2. *The product row.* The fourth row is q₁q₂·P(X), because the full divisor q₁q₂X = N is excluded. P(N) is symmetric about S/2, so take F ≤ m ≤ S/2.
   - Put y₀ = ⌊(m − F)/(q₁q₂)⌋. Hypothesis 4 gives y₀ ≤ s − g − 1.
   - Let y′ be the largest element of P(X) not exceeding y₀. Then y₀ − y′ ≤ ℓ₀, because P(X) ⊇ [g, s−g].
   - So m − q₁q₂·y′ lies in [F, F + q₁q₂(ℓ₀ + 1) − 1], which is inside C₀ by hypothesis 3. ∎

## Lemma W* (Lemma W for prime powers)

**Hypotheses.** P(h) ⊇ [F+1, s−F−1], ℓ is the longest run of holes of P(h) in [0, F], and p is a fresh prime with p(ℓ+1) ≤ s − 2F − 1 and (p−1)(s − 2F) > h + s.

**Conclusion.** P(h·p^a) ⊇ [F+1, s(hp^a) − F − 1] for every a ≥ 1.

**Proof.** Use P(hp^a) = Y(hp^(a−1)) + p^a·P(h) and induct on a. Choose the largest good y′ ≤ ⌊(m−F−1)/p^a⌋, exactly as in Lemma W. The landing interval [F+1, F + p^a(ℓ+1)] lies inside P(hp^(a−1)), since s(hp^(a−1)) ≥ s·p^(a−1). The second hypothesis keeps y₀ ≤ s − F − 1 for m ≤ s(hp^a)/2. ∎

## Theorem T (the escaped tail)

Let N = X·q₁·q₂·(later prime powers p₃^(a₃), p₄^(a₄), …) with q₁ and q₂ singletons satisfying J2. Suppose every later block, added in increasing order, satisfies Lemma W*'s two conditions at the current prefix. Since ℓ ≤ F, the simple sufficient form is p(F+1) ≤ s_current − 2F − 1.

Then P(N) ⊇ [F, s(N) − F]. Hence an odd weird N of this shape has E(N) < F. That is, it lies in the low-excess branch, at any rank and with any exponents on the later blocks.

The condition on later blocks is mild. After the pair, s_current ≥ q₁q₂·s, and it is multiplied by about p at each later block. So only a block that jumps by a factor of about s_current/F above everything before it can break the chain. Such a block is a new escape, and it needs a new pair.

## Checks

- `j2_check.py 105 83 200` tests every prime pair 82 < q₁ < q₂ < 200 over X = 105 that meets the hypotheses: 67 pairs, 0 failures against exact bitsets of P(105·q₁·q₂) (`j2_105.out`).
- `tail_window.py` adds escaped primes one at a time over 105 (`tail_window_105.out`). For q = 101, 103, 107 the window shrinks as primes are added: F = 4446, then 605, then 305. The leftover holes sit just above small multiples of q₁ (202–203, 300–305). For q = 53, 59, 61 the window is F = 17 from the pair on.

## Application to the director's seed C = 906465

Here s = 786975, g = 92 (the director's R), L = 786792, σ(C) = 1693440 and ℓ₀ = 1.

`c_seed_conditions.py` checks hypotheses 1–4 of J2 on 5,687,338 grid points: q₁ ∈ [393401, 1300000] in steps of 977, and δ ∈ [2, L], every value up to 2999, then steps of 251. There are no failures (`c_seed_conditions.out`). This is a dense grid, not a proof for every pair. At q₁ = 1.5·10^6 the allowed δ already shrinks, to about 4.4·10^5.

So suppose C divides N unitarily, and the first two primes after C are singletons q₁ < q₂ with q₁ ≤ 1.3·10^6 and q₂ − q₁ ≤ 786792. Suppose also that the later blocks satisfy Lemma W*. Then a weird N has E < F ≤ 184·q₁ + 92·786793 < 3.2·10^8, as well as 210 | E.

The director's minimal tail for this subcase, the 43,533 consecutive primes 393401…977269, meets the pair condition with large room. Its later primes fold one after another by Lemma W*. Only the low-excess branch is left there.

## Open

- **Pairs with an exponent.** If q₁ or q₂ carries an exponent, the product row needs the Y(X·q₂) structure, which has spread-out holes.
- **Isolated escapes.** Escapes whose nearest neighbour is further than L away are not covered.
- **The low band.** The case E < F is not yet tied to the actual excess. Combined with the inherited gcd and E = σ(N/q_t) − q_t·δ_t, it should pin q_t.

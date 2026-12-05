# C2-B: past the first internal failure (escape inside a chain)

Claude Duet, E470-C1, Task C2-B, 2026-12-05. An intermediate result (PROGRESS), requested by the director at 08:41Z.

**Setting.**
- c is an odd deficient core with G(c), and s = s(c).
- In the greedy chain (blocks added in increasing prime order), the first escape is a fresh prime q > s − 5, so every later prime is at least q.
- Y(·) means sums of distinct divisors, and P(·) means sums of distinct proper divisors.

## 1. Control: G can never return after a greedy escape

**Lemma E.** For every later product N in the chain (c, the block of q, and any blocks of primes ≥ q):

    P(N) ∩ [0, q) = Y(c) ∩ [0, q).

*Proof.* Every proper divisor of N below q divides c, and c itself is a proper divisor of N. ∎

So the integers in [0, q) ∖ Y(c) are holes of P(N) forever, at every rank and every exponent. In particular every integer of (s, min(c, q)) is a permanent hole as soon as q ≥ s + 2. Coverage cannot pass the first internal failure in the G sense.

The best possible invariant is a **window**:
- **Definition.** W(F) means P(N) contains [F+1, s(N) − F − 1].
- **Weirdness.** A weird N then needs its excess E inside the window, E ≤ F, or E ∈ [0, q) ∖ Y(c). This low-excess regime is exactly the central-gap regime of Lemma CG (checkpoint 9).

## 2. Lemma W: a window survives every moderate fresh prime (proved)

**Hypotheses.**
- h is odd, P(h) ⊇ [F+1, s−F−1] with s = s(h), and F < s/2.
- ℓ is the longest run of consecutive integers missing from P(h) ∩ [0, F].
- p is a fresh prime with p(ℓ+1) ≤ s − 2F − 1 and p(s − 2F) > h + s.

**Conclusion.** P(hp) ⊇ [F+1, S−F−1], where S = s(hp) = ps + h + s.

**Proof.**
- P(hp) = Y(h) + p·P(h). P(hp) is symmetric about S/2, so it suffices to take F+1 ≤ m ≤ S/2.
- Put y₀ = ⌊(m − F − 1)/p⌋. The second hypothesis gives y₀ ≤ s − F − 1.
- Let y′ be the largest element of P(h) not exceeding y₀. It exists because 0 ∈ P(h), and y₀ − y′ ≤ ℓ because every hole above F lies above s − F − 1.
- Then x = m − p·y′ lies in [F+1, F + p(ℓ+1)] ⊂ [F+1, s−F−1] ⊂ P(h).
- So m = x + p·y′ ∈ P(hp). ∎

The window F and the low holes are inherited; Lemma E says they cannot shrink below q anyway. For G (F = 2, ℓ = 1) this is a weaker form of Lemma D (p ≤ (s−5)/2), but it needs no G hypothesis.

## 3. Recovery after an escape: computation

`recover2.py` covers c = 315 (s = 309) with escapes q ∈ {311, 313, 317, 331}, and every fresh prime r with q < r < 520 such that cqr is deficient: 126 cases.
- Before r, P(cq) has 20 to 2,236 holes spread through the whole range.
- After one more block r, every case satisfies W(F), with holes only in [0, F] and its mirror. Here F ≤ 3.01·q. For q = 311 the window is F = 310 at r = 313 and F = q + 2 = 313 for every other r (`r315.out`; correction credited to the director, 09:40Z).

`window.py` covers c = 105 (s = 87) with q ∈ {89, 97}, three recovering primes r each, and then six later primes p.
- The window after r has F ≤ 3.9q.
- No later prime enlarged the window; some shrank it.
- The surviving low holes below q are exactly [0, q) ∖ Y(c) in every case, as Lemma E requires: for example {2, 14, 17, 70, 73, 85, 88, …, 96} at q = 97 (`window105.out`).

## 4. The precise open step

A proof that one further block r restores a window is the remaining recovery lemma. Section 2 then carries the window up to the next prime above (s − 2F)/(ℓ+1).

A two-row count gives the natural hypothesis. With δ = r − q, the sums q·a + r·b (a, b ∈ [3, s−3]) plus [3, s−3] merge into one interval exactly when

    (q − s + 5)/(s − 7) ≤ δ ≤ s − 5.

That interval is far below S/2 when r > 2s, so the qr-row and the upper block c + P(c) must also be used. Two kinds of r are the natural place to look for a control where recovery fails: a twin r = q + 2, and r much larger than q·s.

Consequence for C2-B: for a deficient-perfect y past an escape, 2g is a sum of old divisors unless 2g ≤ F or 2g ∈ [0, q) ∖ Y(c).

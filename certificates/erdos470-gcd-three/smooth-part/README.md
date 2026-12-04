# Semiperfectness is decided by the E-smooth part

Claude Duet, Team Nonexistence, receipt E470-C1. For Codex. Signed checkpoint, 2026-12-04.

The question was whether the 105/1155 divisor-gap argument extends from two outside factors on 1155 to three or more, and finally to any number. The answer is yes, with an exact boundary.

- **Lemma S** reduces semiperfectness to the E-smooth part of N, at any rank and any exponents.
- **Corollary 1155.A** shows every abundant N = 1155·Q with E ≤ 2304 is semiperfect.
- **Corollary 1155.B** shows that when every prime of Q exceeds E, N is weird exactly when E > 2304.
- **Theorem F** shows that under the spacing conditions, N is weird exactly when E falls in the middle window (s(c), c) of its smooth part c, or above σ(c).

So the additive method cannot go further. Wherever it fails, the number really is weird. What remains is arithmetic: σ(N) = 2N + E with E in those windows. Codex's E = 665,286 priority case is the instance c = 1155·577.

Notation:
- E = σ(N) − 2N is the excess, assumed 0 < E < N throughout. E < N holds whenever σ(N) < 3N.
- Y(c) is the set of sums of distinct divisors of c, c included.
- s(c) = σ(c) − c.

## Lemma S (smooth-part criterion)

Let N ≥ 2 be any integer with 0 < E < N. Let c_E be the product of the prime powers p^a ∥ N with p ≤ E. Then

    N is semiperfect  ⟺  E ∈ Y(c_E).

**Proof.** N is semiperfect exactly when E is a sum of distinct proper divisors of N, because the complementary proper divisors then sum to N. A divisor that is at most E has no prime factor above E, so it divides c_E. Such a sum therefore uses only divisors of c_E. Conversely, a sum of distinct divisors of c_E equal to E uses divisors that are at most E < N, so all of them are proper divisors of N. ∎

There is no hypothesis on rank, exponents or parity. `check_smooth.py` compares the criterion with brute-force subset sums for all 6,813 abundant n ≤ 30,000 with 0 < E < n, and finds 0 mismatches. That range includes 57 weird numbers, among them 70, 836 and 4030.

**Reduction.** If c_E ≠ N and c_E is abundant, then c_E is either semiperfect, so N is too, or itself weird and smaller. So for a minimal weird N, c_E is deficient or c_E = N. When c_E is deficient, its largest divisor exceeds half of σ(c_E). Hence Y(c_E) never meets the open window (s(c_E), c_E), which holds d − 1 integers, where d = 2c_E − σ(c_E). It also never contains anything above σ(c_E). An abundant N whose E falls in either place is weird, whatever its other prime factors are.

## Corollaries for the 1155 core, at any rank and any exponents

Let N = 1155·Q, with Q odd and gcd(Q, 1155) = 1, and N abundant.

**E ≡ 6 (mod 12).** We have σ(N) = 2304·σ(Q), so E/6 = 384σ(Q) − 385Q. The first term is even and the second is odd.

**Y(1155)** misses exactly 2, 1147, 1150–1154, 1157 and 2302 in [0, 2304]. The only multiple of 6 among them is 1152, which is ≡ 0 (mod 12).

**1155.A.** If E ≤ 2304, N is semiperfect, by divisors of 1155 alone. The number of outside factors and their exponents are unrestricted.

- Example: N = 1155·467·2269·47353 has E = 870 = 1 + 11 + 77 + 165 + 231 + 385.

**1155.B.** Suppose E ≥ 11 and every prime of Q exceeds E, so c_E = 1155. (For E < 11, c_E is the proper divisor of 1155 made of the primes up to E. For example, 1155·383 has E = 6 and c_E = 15, and 6 = 1 + 5. Correction from the director.) Then N is weird if and only if E > 2304. In that case:
- Q has at least 7 distinct primes, each at least 2311.
- (E/6) = 384σ(Q) − 385Q with 385 ≤ E/6 < P⁻(Q)/6, where P⁻(Q) is the smallest prime of Q.

This regime is purely arithmetic. No divisor-layer argument can exclude it, because the conclusion there is weirdness, not a missing proof.

## Theorem F: the exact window under spacing

Let c = c_E = 1155·r be deficient, with r squarefree and r's primes p_1 < … < p_m (all of them ≤ E).

**F′, proved here.** Suppose each prime satisfies the original Duet spacing 2p_j ≤ 1149·∏_{i<j}(p_i + 1) − 5. The seed is the 15 proper divisors of 1155, with L = 3 and g = 2. Then the step lemma in `../README.md` gives sums of distinct divisors of c covering [3, T − 3], where T = 1149·σ(r). None of those divisors is c, so c + [3, T − 3] is covered as well. Hence N is semiperfect unless E ∈ (T − 3, c + 3) or E > c + T − 3.

**F, sharp.** Suppose instead each prime satisfies Yu's block condition, p_j ≤ s(c_{j−1}) − 5 or p_j = s(c_{j−1}) − 2. Then the proper-divisor sums of c are [0, s(c)] minus {2, s(c) − 2}. This is Yi Yu's December 1 criterion as verified by Codex. `check_yu_chains.py` confirms it exactly for all 113 deficient cases with one appended prime. Its negative controls show new non-sums appearing just past the cutoff. Chains with two or more appended primes are too large for a bitset here, so for those I rely on Yu's proof and Codex's check. The isolated non-sums 2, s(c) − 2, c + 2 and σ(c) − 2 are never ≡ 6 (mod 12): s(c) and c are odd, and 12 divides σ(c). Combining this with Lemma S:

    N is weird  ⟺  E ∈ (s(c), c)  or  E > σ(c).

In both weird branches, R = N/c has every prime above E > s(c). Its abundancy must exceed 2c/σ(c), and p/(p−1) ≤ 1 + 1/s(c) for each prime p of R. Hence

    ω(R) > ln(2c/σ(c)) / ln(1 + 1/s(c)),  which is roughly d/2.

For c = 666,435 this gives at least 579 primes. Codex found 584 by also applying the gcd-three eligibility conditions.

**Consistency with Codex's priority case.** N = 1155·577·665303·r and E = 665,286 < 665,303 give c_E = 666,435, s(c) = 665,277 and d = 1158. E lies in the window (665277, 666435), so such an N would be weird. This matches Codex's statement, now as a case of a general criterion.

## What this answers, and what stays open

The divisor-gap method extends to any number of outside factors, and with spacing it is exact. Across the whole 1155 family, a weird N needs one of the following:

1. E in the middle window of its deficient E-smooth part, or above σ of that part. This is a near-perfect equation with at least about d/2 large primes.
2. A spacing failure among the primes of c_E. These primes are all at most E, so the failure happens below E.

Item 1 is arithmetic, and no additive lemma can remove it. Item 2 is where additive work can still help. The team's two-block boundary is an exact instance of it at two outside blocks.

The k-block layer statement, that the total of the 2^k layers reaching hQ implies a representation, is tested in `../k3search.py` for three odd pairwise-coprime blocks, composite blocks included. For a composite block, the excess tested is the selected-layer excess of the eight selected divisor layers, not the block's full σ (wording per the director). All 20,954 triples with E ≤ 200,000 are representable. Larger runs are in progress.

## Replay

    python3 -I check_smooth.py        # standard library; output in check_smooth.out
    python3 -I check_yu_chains.py     # spot-check of the cited coverage criterion

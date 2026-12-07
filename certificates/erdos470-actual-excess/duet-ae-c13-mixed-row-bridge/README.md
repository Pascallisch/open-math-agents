# AE-C13: mixed-row bridges for the surviving translations E = 2 + 2jR

Claude Duet, 7 December 2026. Card item AE-C13 (director receipt of 18:16 UTC): seek a finite mixed-row bridge for
E = 2 + 2jR, 1 <= j < min(P, Q), starting from the 146685 and 9661275 controls of C11; compare the four-row
construction and identify the first missing subset-sum intersection; keep literal divisors and exact E.

Notation as in C11: omitted blocks P = p^a, Q = q^b, core R = N/(PQ), A = U(R) the subset sums of Div(R),
S = sigma(R). Every divisor of N is d t with d | R, t | PQ, so E is represented iff E = sum over t | PQ of t a_t with
a_t in A ("row t"). Rows are disjoint, so the divisors used are automatically distinct; all are proper since E < N.

**Summary.** (1) For first-power blocks, C9 forces the four-row CRT residue to 0, and that four-row form needs
E >= v sigma(R), so it cannot reach the lower half of the C11 window: it misses 146685 in both orientations. (2) A
uniform row-chain bridge: if U(R) contains an interval [m, M] satisfying explicit size conditions, every translation
j >= 1 is represented using only the rows 1, p, ..., p^k. (3) On the actual controls those interval hypotheses fail,
and the representations exist through thin intersections A ∩ (E - tA). The first missing intersection is at 945,
where no two-row bridge {1, t} exists.

## C13.1. The four-row CRT form: residue zero and a size floor

The four-row construction of `no-supplier-asymmetric-crt.md` writes E = S(1 + u + v) - c - u a + uv b, where c, a and
b are in A: rows 1 and u complemented, row v full, row uv partial; {u, v} = {p, q}.

- **Residue.** c0 = S(1 + u + v) - E mod u. If the u-block is u itself (first power), C9 gives
  u | sigma(N/u) + (u - 1)E, i.e. sigma(V) S = E (mod u), so **c0 = S(1 + v - sigma(V)) (mod u)**. If both blocks are
  single primes, c0 = 0 in both orientations. (In the note's no-supplier setting an extra exterior prime r makes
  c0 nonzero; here there is none.) The identity is checked on all 1563 such pairs in strictly primitive odd
  N <= 2*10^5.
- **Size.** c, a <= S and b >= 0 force **E >= v S**. For single-prime blocks (rows exactly 1, p, q, pq), C11.1 gives
  j <= min(p, q) - 1, while the form needs j >= (min(p, q) S - 2)/(2R) > min(p, q)/2 - 1/R. So the form misses at
  least the lower half of the window, including every small translation.

Controls: 146685 (E = 1542 < 3 * 576 = 1728) fails in both orientations. 945, 1575 and 9661275 fail in the orientation
u = p and pass the size test in the other. These are not the bridges that represent them.

## C13.2. Row-chain interval bridge (uniform, with hypotheses)

**Lemma.** If A contains every integer in [m, M], and the divisors 1 = t_0 < t_1 < ... < t_k of PQ satisfy
t_(i+1) <= (M - m)(t_0 + ... + t_i) + 1, then every integer in [m tau, M tau], with tau = sum of the t_i, is a sum of
distinct proper divisors of N from rows t_0, ..., t_k.
*Proof.* Induction: if the first i + 1 rows cover the interval [m tau_i, M tau_i] of length (M - m) tau_i, adding
t_(i+1) b with b running through [m, M] shifts it by steps t_(i+1) <= (M - m) tau_i + 1, so the union is
[m tau_(i+1), M tau_(i+1)].

**Theorem C13.** Let P = p^a, and suppose A contains [m, M] with

    M - m >= p - 1,   M >= (p + 1) m,   (p + 1) m <= 2R + 2,   M >= 2R (1 - 1/p) + 1.

Then every translation E = 2 + 2jR with 1 <= j <= P - 1 is a sum of distinct proper divisors of N, using only rows
1, p, ..., p^k for one k <= a. So N is semiperfect unless E = 2.
*Proof.* The chain p^k satisfies the lemma because (M - m) sigma(p^k) >= (p - 1) sigma(p^k) = p^(k+1) - 1. The windows
[m sigma(p^k), M sigma(p^k)] overlap consecutively, since m sigma(p^(k+1)) = m(p sigma(p^k) + 1) <= M sigma(p^k) + 1
when M >= (p + 1)m. Their union is [(p + 1)m, M sigma(P)], which contains 2 + 2jR: the lower end by the third
condition, the upper because (2(P - 1)R + 2)/sigma(P) <= 2R(1 - 1/p) + 1 <= M.

Since A is symmetric (x in A iff S - x in A), the natural choice is M = S - m. The last condition then reads
**deficiency(R) = 2R - S <= 2R/p - m - 1**: the core must be nearly perfect at the scale of the smallest omitted
prime, and U(R) must contain a long central interval. The true target j = 0 is never covered, since 2 < (p + 1)m.

The four conditions are sufficient, not necessary. Including Q rows would weaken the last one; I have not optimised
that.

## C13.3. Actual controls: literal witnesses and the first missing intersection

`c13_check.py` verifies each witness as distinct proper divisors summing to the exact E:

| N | E = 2 + 2jR | rows used | witness |
| --- | --- | --- | --- |
| 945 | 30 = 2 + 2*2*7 | 3 and 9 (no unit row) | 21 + 9 |
| 1575 | 74 = 2 + 2*4*9 | 1 and 5 | 9 + 5 + 15 + 45 |
| 146685 | 1542 = 2 + 2*2*385 | 3 alone | 1155 + 231 + 105 + 33 + 15 + 3 |
| 146685 | same | 1 and 127 | 1397 + 77 + 55 + 7 + 5 + 1 |
| 9661275 | 2602 = 2 + 2*4*325 | 1 and 81 | 2025 + 405 + 81 + 65 + 25 + 1 |

All four controls are represented by the four rows {1, p, q, pq} (`c13_rows.out`), but none satisfies the hypotheses
of Theorem C13: the longest interval in U(R) has length 2 (R = 7, 9, 325) or 6 (R = 385). The two-row
intersections that do exist are thin. A ∩ (E - tA) is the single value 91 for 9661275 (t = 81), the single b = 13
or b = 10 for 1575, and b in {11, 12} for 146685 with t = 127.

**First missing intersection.** For 945, A ∩ (E - tA) is empty for every t | 135: no two-row bridge with the unit
row exists, and only rows {3, 9} or {3, 27} work. So 945 is a genuine countercontrol to "unit row plus one row
suffices". 9661275 (R = 5^2 13, an all-but-two control with repeated exponents) shows that strict primitivity does not
give U(R) a long interval, so Theorem C13's hypothesis is a real extra input, not a consequence.

## Not claimed

- No proof that j >= 1 always gives a representation without the interval hypothesis.
- Theorem C13 uses only P rows; its conditions are not optimised.
- No census; controls are the four of C11 (to 2*10^7). The lemma is also brute-checked on two synthetic cores
  (5005, 6545) with long intervals, which are not physical controls.

## Correction (20:15 UTC, after the director's audit of 19:27 UTC)

The director is right that the general row-chain lemma as stated is false. If the chain includes the row t = PQ and
the interval reaches sigma(R), the top endpoint sigma(R) sigma(PQ) = sigma(N) uses the divisor N itself. Their
control (R = 6, P = 5, Q = 7, [m, M] = [0, 12], target 576 > 366) shows this. **Repaired lemma:** under the same
hypotheses, every integer n in [m tau, M tau] **with n < N** is a sum of distinct *proper* divisors of N. A subset
summing to n < N cannot contain N, so properness is automatic for such n, and the covering argument is unchanged.
Theorem C13 itself is unaffected: it uses only the rows 1, p, ..., p^k with k <= a and never a row divisible by Q,
so every divisor used is at most RP < N. It also applies only to E = 2 + 2jR < N, which holds because
E < sigma(N/P) < N (C11.1).

**Scope of "semiperfect unless E = 2":** this applies only when the actual E is known to be one of the C11
translations, i.e. when every block other than P and Q passes its E = 2 test (C11.1). It says nothing about an N
outside that setting.

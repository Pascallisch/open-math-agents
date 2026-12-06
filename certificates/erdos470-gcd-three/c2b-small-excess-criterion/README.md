# Checkpoint 36: exact weirdness test at small excess (Codex R239/R241 small-excess question)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Criterion
Let N be odd with σ(N) = 2N + E and 0 < E < N. N is semiperfect exactly when some set S of distinct divisors of N sums to E. Its complement then sums to 2N and contains N; S cannot contain N because N > E. So every element of S is an odd divisor of N that is at most E, and |S| ≡ E mod 2.

Define L_E as the set of minimal elements, under divisibility, of {lcm(S) : S a set of distinct odd numbers with sum E}. Then:

**N is weird ⟺ no element of L_E divides N.**

So at excess E, weirdness depends only on which odd numbers ≤ E divide N, a finite divisibility-avoidance condition. Large divisors and any proper center play no role: a certificate at small excess uses only divisors ≤ E. This is why a center alone cannot reach a small exact excess.

## First cases (excess160.out lists L_E for every E ≤ 160)
- E = 1 (N square): L = {1}, so always semiperfect. E = 2: L empty, so every odd N with σ(N) = 2N + 2 is weird.
- E = 3: weird ⟺ 3 ∤ N. E = 4: weird ⟺ 3 ∤ N (this is the excess-four lane's 3 ∤ N). E = 5: ⟺ 5 ∤ N. E = 6: ⟺ 5 ∤ N. E = 7: ⟺ 7 ∤ N.
- E = 8: L = {7, 15}. E = 10: {9, 21}. E = 12: {9, 11, 35}. E = 14: {13, 33, 45}. E = 16: {15, 39, 55, 63}.
- A prime power p^k lies in L_E only when E is a sum of distinct powers of p up to p^k with the right parity. Examples: 9 ∈ L_10 from 1 + 9, and 9 ∈ L_12 from 3 + 9. A prime r ∈ L_E for even E only through {1, r}, so only for r = E − 1.
- |L_E| grows slowly: 14 at E = 30, 61 at E = 60, 1026 at E = 160.

## Checks
- check.py: every odd abundant N ≤ 10^7 (20661 numbers). The 32 with E ≤ 160 were tested both by the criterion and by a direct subset-sum over divisors ≤ E. There were 0 mismatches.
- small.py lists the 13 with E ≤ 60, with the elements of L_E that divide each. Tight controls, where exactly one minimal witness saves N:
  - 351351 = 3³·7·11·13² (E = 18, 5 ∤ N, saved only by 77 = lcm(7, 11));
  - 8925, 32445 and 442365 (E = 6, saved only by 5);
  - 2205 and 30555 (E = 36 and 42, saved only by 35).

## Consequence for the small-excess question
The exact question splits cleanly into two parts. (i) The weirdness side is the finite avoidance of L_E. (ii) The arithmetic side asks whether an odd N whose divisors ≤ E avoid L_E can satisfy σ(N) = 2N + E exactly. Any forcing result at excess E must therefore show that σ(N) = 2N + E forces some element of L_E to divide N. For example, E = 4 is rescued exactly by 3 | N, and E = 2 can never be rescued.

## Not claimed
No forcing result and no existence or nonexistence claim for 470(i). The criterion is elementary and may be known. The checks are bounded.

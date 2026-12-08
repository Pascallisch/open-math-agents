# AE-P28-R: certified complete cover of P28 per b, via the K-reduction and Howgrave-Graham

Problem: 2A p^a r − sσ(p^a)(r+1) = 6, where A = H_b = V x^b, s = σ(A), D = 2A − s.
Here a ≥ 2, and p ≠ r are fresh primes (> p* = 100088415977033524). Both orderings are allowed.

## Theorem (per b, all a ≥ 2, both branches)
Assume p > 5 and D ∤ s+6. (The second fails only for the P27 one-prime core; P27 core1 checks D ∤ s+6 for all b ≤ 400.)
Put E(p) := D p^a − sσ(p^{a−1}) = 2A p^a − sσ(p^a), N0 := s(s+D+6) + 6D, and
K_{b,a} := D N0^a − s Σ_{j<a} N0^j (6D)^{a−j} = D(2A N0^a + 6(6D)^a)/(2A+6), a fixed integer > 0.

Then every solution satisfies all of the following.
1. t := s(r+1) − (Dr−s)(p−1) ≥ 1. (t < 0 forces p^{a−1} < 6; t = 0 forces D r = s+6.)
2. t·E(p) = N0 − 6Dp. Proof: R1 gives tσ(p^{a−1}) = Dr − s − 6; then eliminate r.
3. E(p) | K_{b,a}. Proof: 6Dp ≡ N0 mod E, substituted into (6D)^a E(p).
4. p ≥ ⌈2A/D⌉ − 1. By B1, p = ⌈2A/D⌉ − 1 is the only candidate below 2A/D.
   For p > 2A/D: E(p) > p^{a−1} j(p), where j = Dp − 2A, and p^{a−1} j(p) < N0. This gives p ≤ p_max(b,a).
   Once ⌈2A/D⌉^{a−1} j(⌈2A/D⌉) ≥ N0 the range is empty for this a and every larger one. **So a is bounded for each b.**
5. Let g1 = gcd(D, s(s+6)). A prime q dividing gcd(E, D) divides N0 − 6Dp ≡ s(s+6) (mod D), so q | g1.
   Let E1 be E with the primes of 6·g1 removed. Then gcd(E1, 6D) = 1, E1 divides K1 (K with its 6D-primes removed), E1 divides 6Dp − N0, and E1 ≥ E/Kbad, where Kbad is the 6g1-smooth part of K.
   For p ∈ [lo, hi]: gcd(6Dp − N0, K1) ≥ B := ⌊lo^{a−1} j(lo)/Kbad⌋.
6. Hence, on each interval, p is a root of the certified Howgrave-Graham polynomial (‖h‖√n < B^m) for the linear form 6D·p − N0 modulo K1.
   Every root in the interval is returned (hg2.py = P16 hg.py, sha256 a2d640b8…, with the final N % x filter removed) and tested exactly.

Cover = {⌈2A/D⌉−1} ∪ [⌈2A/D⌉, ⌈2A/D⌉ + 10^5) by exact test ∪ certified HG intervals up to p_max, for every a until the range is empty.
This covers **both** branches (p < r and p > r), all a, and the B1 side. N1 and M0 are not needed, so it also covers b=6 and b=121, where M0 is open.

## Coverage (hg.jsonl; 0 lattice candidates, 0 solutions everywhere)
| b | a certified (HG + exact) | first empty a | HG intervals | max lattice dim | lattice candidates | solutions | core-sec | status |
|---|---|---|---|---|---|---|---|---|
| 1 | 2..5 | 6 | 123 | 18 | 0 | 0 | 8 | CLOSED (all a>=2) |
| 4 | 2..8 | 9 | 265 | 20 | 0 | 0 | 40 | CLOSED (all a>=2) |
| 6 | 2..9 | 10 | 371 | 20 | 0 | 0 | 104 | CLOSED (all a>=2) |
| 9 | 2..12 | 13 | 548 | 24 | 0 | 0 | 605 | CLOSED (all a>=2) |
| 10 | 2..13 | 14 | 615 | 26 | 0 | 0 | 1211 | CLOSED (all a>=2) |
| 12 | 2..14 | 15 | 742 | 30 | 0 | 0 | 3099 | CLOSED (all a>=2) |
| 13 | 2..12 | - | 761 | 28 | 0 | 0 | 2664 | a=13.. pending |


## Controls
- Toy (A=5): the brute-force part finds 315 = 5·3²·7.
- plant_b1.jsonl: K is replaced by δ·Q, where δ = 6Dp_pl − N0 stripped of 6D-primes and Q is a random 151-digit prime.
  Every valid plant (δ ≥ p^{a−1}j(p)/Kbad, the bound a real solution meets) is found: 11/11 for b=1, a = 2..5.
  Invalid plants near p_max cannot occur for real solutions and are flagged as such.

## What the lattice approach does NOT cover / remaining gap
- **b not yet run:** admissible b ≥ 16 (and 12, 13 if their runs are incomplete; see the table).
  The method applies unchanged, but cost grows roughly like b^3.5 in core time: b=10 took 1.2 ks and b=12 took 3.1 ks.
  Extrapolation: b=40 ≈ 60 core-hours; all admissible b ≤ 40 ≈ 300 core-hours (≈ 75 h on 4 cores).
  **Not launched.** That needs a card. A per-a resumable runner exists (`p28r_hg.py b a0 out`).
- **All heights b at once:** there is no uniform-in-b argument. Each b is a separate finite computation.
- **Hypotheses used:** p > 5 (fresh primes are > p*), and D ∤ s+6 (checked for b ≤ 400).
  The F = 6 family (D r = s+6) would give solutions for every a; it is excluded by P27 for b ≤ 400.
- **r = p** is excluded by distinctness. The exact test reports `distinct`.

## Failed approaches (kept on record)
- Enumerating t, F or r in branch R: about 1e44, 1e61 and 2.4e15 primes respectively.
- Factoring K_{b,a} completely (b=1, a=2: 289 digits; the cofactor after trial division is 276 digits and composite).
- Continued fractions / Legendre on the conic y² = Qt² + 4DCt + 36D²: the right-hand side is too large.
- LMM / Pell: the regulator is too large.
- Coron bivariate: XY ≫ W^{1/3}.
- HG with the full 6D-part (B = E/K_{6D}): the D factor (~1e44) destroys β.
  Fixed by Lemma 5: gcd(E, D) | g1 = 6.
- R1 size argument for a ≥ 3: it reproduces the bound on a (B4) but gives no contradiction by itself.

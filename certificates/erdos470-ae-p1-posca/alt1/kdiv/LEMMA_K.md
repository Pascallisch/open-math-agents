# ALT1 Lemma K: the band reduces to a finite exponent list at each b (Posca, Dec 9, 2026)

Setting: P = H_b·q^{e_s}·R^{e_b} with σ(P) = 2P − 6. Here q < R are fresh primes, q is the smaller one, and e_s, e_b ≥ 2.
Notation: A = H_b, s = σ(A), D = 2A − s, L(q) = Dq − 2A.
q lies in [p1, qmax], where p1 is the least prime > s/D and qmax = 2s/D + 2 (the ordering bound).

## Lemma K (exact)
Apply Lemma S with p := q and r := R. Write k = qs − L(q)(R − 1) and m = (E_{e_s}(q) − 6)/σ(R^{e_b−1}). By Lemma R, m is a positive integer.
1. **Size:** k = (L·m + 2As)/E_{e_s}(q) > 0. Also
   k < L(q)/σ(R^{e_b−1}) + 2As/(L(q)·q^{e_s−1}) ≤ L(qmax)/σ(p1^{e_b−1}) + 2As/(L(p1)·p1^{e_s−1}) =: κ(e_s, e_b).
2. **Fixed divisor:** D(qs − k) = s·L + 2As − D·k, and L | qs − k. Therefore **L(q) | N_k := 2As − D·k**, a fixed integer for each k.

So if κ(e_s, e_b) ≤ K0 + 1, every solution with those exponents has k ∈ [1, K0] and L(q) is a divisor of N_1, …, N_{K0} in the residue class −2A mod D.
The HG divisor-in-residue-class cover (the P28-R tool `hg2.hg_interval`) finds all such q in [p1, qmax]. N_k does not depend on the exponents, so **one cover per k closes every such exponent pair at once.**

## Certification (run_b.py → run_all.jsonl)
- Each q ∈ [p1, qmax] is covered:
  - by brute force for the first 2000 integers;
  - then by certified HG intervals (lattice dimension ≤ 5), using x' = D'q − A' with D' = D/g1, A' = 2A/g1, g1 = gcd(D, 2A), and the cofactor N'' stripped of D' primes.
- Any candidate q would be tested exactly: L | N_k, then R = (qs − k)/L + 1, then the σ equation for all exponents ≤ 200.
- **Results:**
  - b = 1, K0 = 1000: 0 divisor candidates, 0 solutions.
  - b = 1..40, K0 = 100: 0 divisor candidates, 0 solutions (see run_all.jsonl).
- Controls:
  - plant.out: 5/5 planted divisors L(q0) | N recovered, across the whole q range.
  - ctlK.out: 110/110 small-d brute-force toy solutions satisfy k > 0, L | 2As − Dk, and the κ bound.

## RESULT (combined with Lemma T)
At each b ≤ 40, ALT1 has no solution except possibly for a finite explicit list of (e_s, e_b): exponent of the smaller prime, exponent of the larger. These are the pairs not excluded by Lemma T (in either role) and with κ > K0 + 1.

**b = 1: 48 pairs remain.**
- (2, 2..7)
- (3, 2..9)
- (4, 2..11)
- (5, 2..13)
- (6, 2..4)
- (7, 2..4)
- (8, 3..4)
- (9, 3..4)
- (10, 4)
- (11, 4)

Everything else at b = 1 is closed: every other (a, c) ≥ 2 and all fresh primes, including the whole infinite band c/2 − 2 < a < 2c + 4.

**b ≤ 40 (all 40 values of b, K0 = 100):** 0 candidates. The remaining list grows with b: 48 at b = 1, 74 at b = 2, 108 at b = 4, 192 at b = 6, 322 at b = 9, 571 at b = 13, 1115 at b = 20, 3801 at b = 40. The maximum exponent is about 2.6b + 10. Every list is explicit and finite (summary_all.out; the pair lists are in run_all.jsonl). The b = 1 list is in left_b1.txt.

## Rigour checks (verifyK.py / verifyK.out)
- **(a) Unbounded exponents:** run_b.py lists pairs only inside [2, 400)². κ is nonincreasing in each exponent, and the first Lemma T condition is monotone. Every pair with an exponent ≥ 400 is closed at all 40 values of b (0 failures).
- **(b) Toy pipeline:** on 61/61 brute-force toy solutions with small generic d, the following hold: k > 0, N_k > 0, L(q) | N_k, and the exact k-bound; the cover returns the planted q. On toy cores the HG step **refused** to certify (tiny N) and raised an error instead of passing, which is the intended fail-safe. The window there was brute-forced. HG at real scale is tested by plant.out (5/5).
- **Hypotheses used:**
  - E_{e_s}(q) > 6, since E > L(p1)·p1 > 6.
  - q ≥ p1 > θ, so L > 0 (asserted).
  - R > q ≥ p1.
  - The ordering bound min < 2s/D + 2.
  - D·Rmax1 − 2A < As/3, asserted in lemT.py for b ≤ 40; this is used by the Lemma T exclusions in the pair list.
  - N_k > 0 (asserted).
  - The HG step strips primes shared with D' (x' is coprime to D'). A break at β ≥ 1 is sound, because then x' > N'' cannot divide N''.

## What remains
Per b, the listed low-exponent pairs, where κ is huge because one exponent is small:
- If e_b is small, the term L/σ(R^{e_b−1}) is large: k can be about L/R.
- If e_s is small, the term 2As/(L·q^{e_s−1}) is large.

The pilot covers q − s/D ≤ 1.5e7 for these pairs, with a ≤ 40 and all c. Coron (coron/) certifies (2, 2) boxes K = 24 and K = 56 only.

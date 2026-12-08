# AE-P29: three fresh singletons H_b·p·r·q (Posca, START Dec 8 2026; card 25430e1107)

Equation: σ(A p r q) = 2A p r q − 6 with A = H_b, s = σ(A), D = 2A − s. Expanded:
  **D·prq − s·(pr + pq + rq + p + r + q + 1) = 6.**

**Last-prime identity.** q = (s(p+1)(r+1) + 6) / ((Dp − s)r − s(p+1)).
The denominator must be positive; positivity of the remainder, distinctness and primality are then checked.

**Two-prime form for fixed p (P27 core2 with A' = Ap, s' = s(p+1), D' = Dp − s):**
  (D'r − s')(D'q − s') = K'(p) = 2Ap·s(p+1) + 6D'.

**Ordering bounds (p < r < q).**
- From (1+1/p)(1+1/r)(1+1/q) = (2A − 6/(prq))/s < 1 + D/s: p > s/D.
- From (1+1/p)³ > (1+1/p)(1+1/r)(1+1/q): p < 3s/D + 3. For b=1 that is (1.0009e17, 3.0027e17).
- Given p: r ∈ (s'/D', s'/D' + √K'(p)/D'].

**N1.** Every new singleton is ≡ 1 (mod 3) (P27 N1), and b must be admissible.

**First surviving configurations, b=1 (first.jsonl).** These are the three smallest admissible p > s/D with p ≡ 1 (mod 3):
p = 100088415977033527, 100088415977033611, 100088415977033749.
Each (r, q) problem was solved completely by certified HG (P16 hg.py, as in P27 core2):
0 divisor hits and 0 solutions; 8040, 231 and 932 intervals; 34 s, 1.2 s and 4.0 s.

**Scale.** The p range for b=1 holds about 4·10^15 primes (≈1.3·10^15 that are ≡ 1 mod 3), so a per-p sweep is infeasible.
Next step: transfer the P28-R K-reduction. Eliminating q gives W(p,r) = (Dp − s)r − s(p+1) dividing a quantity polynomial in p. This needs a second elimination to reach a fixed modulus. That is the first open mathematical step.

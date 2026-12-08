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

## 6:10 AM ET — attempt to transfer E | K to three primes (p29_ident.py, all exact)
u = Dp − s, v = Dr − s, W = W_q := Dpr − s(p+r+1) = (s(p+1)(r+1)+6)/q (the last-prime denominator).
(Q1) u·v = 2As + D·W. For W = 6 this is P27's two-prime identity, so W is "the excess passed to q".
(Q2) W | K'(p) = 2As·p(p+1) + 6u, using u·(s(p+1)(r+1)+6) ≡ K'(p) (mod W).
(Q3) W | Ψ(r) = 4A²s²·r(r+1) + 12As·v, from v²K'(p) ≡ Ψ(r) (mod W).
     So W divides a polynomial in p alone AND a polynomial in r alone, but no fixed integer.
     In P28, E(p) was univariate and divided a linear form, which allowed the second elimination. Here W is bilinear, and eliminating one variable leaves a modulus depending on the other.
(Q4) Symmetric products: with w = Dq − s, uv, uw, vw = 2As + D·W_{q,r,p}.
Toy: 1155 = 3·5·7·11 over A=3 (s=4, D=2) gives W = 18, q = 11.

Failed / non-uniform:
- Fixed modulus: none found. Each elimination leaves a polynomial modulus K'(p) or Ψ(r).
- Per-W enumeration via (Q1): W ranges up to ≈ s·p ≈ 1e78 (b=1). Worse than per-p.
- gcd trick: g = gcd(u, K'(p)) = gcd(u, 2As p(p+1)) — it controls c in solve2 but gives no uniform bound.
- M0 (prq ≥ L_b = s/6): only gives W ≲ 6p²r², vacuous.
- Bivariate Coppersmith for (p, W) with W | K'(p): no certified bound; heuristic only.
- The Egyptian-fraction view 1/p + 1/r + 1/q ≈ D/s: per-p divisor counting is the known best method.
Cost (cost.jsonl): a per-p certified solve takes about 0.2 s, up to 34 s when p is within ~1 of s/D.
With ≈1.3e15 admissible p for b=1, that is ≈ 2.6e14 core-s. Infeasible, so no sweep.

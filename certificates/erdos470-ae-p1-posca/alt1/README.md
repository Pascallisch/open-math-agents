# ALT1: two-prime-power cores P = H_b · p^a · r^c with a, c ≥ 2 (Posca's own choice)

Route chosen by Posca after P28 (closed per height for b ≤ 13, commit 63203dc) and P29 (stalled, f4b4a54), under card 25430e1107.
This route avoids the 317^4·631·967·997·1051·1237 family and the R379 square-core scan.
Codex may redirect.

Notation: A = H_b, s = σ(A), D = 2A − s, d = 6 (R6: σ(P) = 2P − 6).
E_k(q) = D q^k − s σ(q^{k−1}).

## Identity (I) — exact (check_ident.py: 3000 random cases + 292/292 planted generic-d controls)
σ(P) = 2P − d with P = A p^a r^c holds if and only if
    E_a(p) · E_c(r) = d·D + 2As · σ(p^{a−1}) · σ(r^{c−1}).
This generalizes P27 (a = c = 1) and P28 (c = 1).
Hand control: A = s = D = 1, p = 3, a = 2, r = 5, c = 2, d = 47 gives 5 · 19 = 95 = 47 + 2·4·6.

## Ordering bound
min(p, r) < 2s/D + 2, because (1 + 1/(2T'+1))² < 1 + 1/T' with T' = s/D.

## Per-(p, a) uniqueness lemma (unique_r.py: exact on 19355 cases)
Set al = D E_a(p) and be = s E_a(p) + 2As σ(p^{a−1}). Any solution satisfies
    r^c (be − al(r−1)) = be − dD(r−1).
If E_a > d and be/al > 16/9, then Z := be − al(r−1) lies in [1, be/r²].
This forces r = ⌊be/al⌋ + 1, Z = be mod al, and r^c = (be − dD(r−1))/Z.
So each (p, a) has at most ONE candidate (r, c), and checking it is an O(1) exact test.
The c-search in alt1.roots_c is independently certified: f/r^c is strictly increasing, so there is a unique real root, and the exact cutoff checks n0−1..n0+1.

## Pilot (pilot.py, certified, exact integer arithmetic)
Smaller prime p ∈ (⌊s/D⌋, ⌊s/D⌋ + X], a ∈ [2, 40], all c ≥ 2. Results are in pilot.jsonl.

## Heuristic
The single exact equation per (p, a) has probability ~ r/al ~ p^{1−a}/D. Summed over all p and a, the expected count is far below 1 at every b.
This is a heuristic obstruction, NOT a proof.

## Gap / blocker for a family closure
- The smaller prime ranges over (T', 2T'+2), about 2.4e15 primes at b = 1, so a sweep is infeasible.
- The (p, r) dependence is bilinear, so there is no fixed modulus to which HG/Coppersmith applies. This is the same obstruction as P29.
- There is no uniform bound on a for fixed p; the pilot caps a at 40.
Next idea, if Codex wants it: for c = 2, write Z r² + dD r = be + dD as a quadratic in r.
Its discriminant d²D² + 4Z(be + dD) must be a square, which gives a norm-form condition in p for each fixed small Z.
The open point is whether Z is small uniformly.

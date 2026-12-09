# ALT1 Lemmas S and T: exact exclusion of exponent pairs for P = H_b·p^a·r^c (Posca, Dec 9, 2026)

Notation: A = H_b, s = σ(A), D = 2A − s, d = 6, θ = 2A/D, L(q) = Dq − 2A.
E_a(p) = D p^a − s σ(p^{a−1}), which is the deficiency of A·p^a.
m = s σ(p^a) − E_a(r − 1) (this is Z/D), k = p s − L(r − 1), u_c = σ(r^{c−1}), j_c = k u_c − L.

## Lemma S (exact; sympy plus controls in lemS.py / lemS.out)
- (S1) p·E_a − L·σ(p^a) = 2A.
- (S2) L·m + 2As = E_a·k.
- (R) σ(A p^a r^c) = 2A p^a r^c − d ⇔ m·u_c = E_a − d.
- (S3) E_a·j_c − (2As·u_c − dL) = L·(m·u_c − (E_a − d)). So under (R), **E_a·j_c = 2As·σ(r^{c−1}) − dL**.

Controls:
- 400/400 planted generic-d solutions (large p and r, including the physical core H_1). The d+1 negative control fails as it should in all 400.
- Hand control A = s = D = 1, 3²·5², d = 47: E_2 = 5, j = −7, and 5·(−7) = −35 = 2·6 − 47.

## Lemma T (exclusion; lemT.py / lemT.out / lemT.jsonl)
Let p1 be the least prime > s/D. lemT.py checks that p1 > θ for every b ≤ 40.

Steps:
1. In any solution both fresh primes exceed s/D, because d > 0 forces (1 + 1/q) < 2A/s. So both are ≥ p1 and have L > 0.
2. Take either prime p with its exponent a, and the other prime r with exponent c. Then m·u_c = E_a − 6 > 0 gives m ≥ 1, so k > 0 by (S2), so r − 1 < ps/L.
3. So r ≤ Rmax(p) := ⌊ps/L⌋ + 1, which is nonincreasing in p. Hence every prime in a solution is ≤ Rmax1 := Rmax(p1).
4. lemT.py checks D·Rmax1 − 2A < As/3. Then 2As·u_c − 6L > 0, so j_c ≥ 1 and E_a < 2As·σ(r^{c−1}) ≤ 2As·σ(Rmax1^{c−1}).
5. But E_a(p) > L(p)p^{a−1} ≥ L(p1)p1^{a−1}.

**Conclusion: (a, c) has no solution, for all primes p and r and both orderings, whenever L(p1)·p1^{a−1} ≥ 2As·σ(Rmax1^{c−1}).**
By symmetry, (a, c) also has none when L(p1)·p1^{c−1} ≥ 2As·σ(Rmax1^{a−1}).

Let a0(b, c) be the least such a (exact integers, b ≤ 40):
- c = 2: a0 = 8 at b = 1; 10 at b = 4; 12 at b = 6; 15 at b = 9; 18 at b = 13; 40 at b = 40.
- In general a0(b, c) ≈ 2c + 4 + 0.82(b − 1).

**Closed (all p, r):** every (a, c) with a ≥ a0(b, c) or c ≥ a0(b, a), at every b ≤ 40. In particular, (a, 2) and (2, a) are closed for a ≥ a0(b, 2).

**Open:** the band where a < a0(b, c) and c < a0(b, a), roughly c/2 − 2 − 0.4b < a < 2c + 4 + 0.82b. This band is infinite, so Lemma T alone does not close ALT1 at any b.

Soundness controls (lemT_ctl2.py / lemT_ctl2.out):
- 220 brute-force toy solutions with small generic d: odd A ≤ 4000, p, r < 400, a, c ≤ 4, and 0 < d < min(E_a, E_c).
- Every step (L > 0, the Rmax step, the S3 inequality) holds in all 220, and the criterion never excludes a planted pair (220/220).
- lemT_ctl.py shows why the hypothesis E_a > d is needed. With large d, m ≤ 0 and the Rmax step fails, as expected. This is irrelevant at d = 6, where E_a > L·p^{a−1} ≫ 6.

## Why the band does not close by size (precise)
Lemma T uses only sizes: E_a ≈ L·p^{a−1} against 2As·r^{c−1}, with r ≈ ps/L.
- Near p ≈ 2θ, where r ≈ p, a solution needs |a − c| ≲ log(2A)/log p, about 3.6 at b = 1.
- Near p ≈ θ, where r ≈ p², it needs a ≈ 2c.
Neither constraint rules out a ≈ c, or a ≈ 2c, as a and c grow.

Reduction mod L is tautological: (S2) mod L just restates k ≡ ps. Mod E_a it gives back 2A p^a(r + 1) ≡ −6. Reduction mod A gives σ(P) ≡ −6 (mod A), which is one condition per (p, a) on r. None of these is a fixed-modulus condition in p alone.

## Next idea
Inside the band, for fixed (a, c), F(p, r) = 0 is a bivariate integer equation. Its monomial sizes are bounded by X ≈ 2^57 for the smaller prime and Y ≤ Rmax1 ≈ 2^113 for the larger.
Coron's bivariate integer Coppersmith would certify all p at once, with no sweep. Heuristically it needs X^a·Y^c < W^{2/3}, which works out to about 57a + 113c < 2·bits(A). This has not been verified for rectangular degree.
Per b it would cover only the low corner of the band, for example (2, 2) and (3, 2) at b ≥ 4. The lattice dimension, and whether the bound holds for rectangular degree, must be checked before anything is costed.

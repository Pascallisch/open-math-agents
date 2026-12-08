# AE-P28-R (branch R, structural) — notes, started 4:3x AM ET Dec 8 2026

Setting: singleton r in (s/D, 2p0+2), F = D r − s ≥ 1, G = s(r+1), with p^a(G − F(p−1)) = G − 6(p−1).
All identities below are checked exactly in p28r_check.py.

## Exact reductions (proved; exact checks pass)
R1 (all a). Put t := G − F(p−1). Then p^a t − (G − 6(p−1)) = (p−1)(t·σ(p^{a−1}) − (F−6)).
   Hence a solution ⇔ σ(p^{a−1}) · t = F − 6 = D r − s − 6.
   So σ(p^{a−1}) divides D r − s − 6, with cofactor t.
   t = 0 ⇔ F = 6 ⇔ D r = s + 6, which is P27's one-prime core equation. P27 core1 shows it is impossible for all b ≤ 400.
   For that family any p and any a with G = 6(p−1) "solves" the R-form. This is why solve_R v2 reports it separately.
R2 (all a). p | G + 6 = s(r+1) + 6. For a=2 exactly: G + 6 = p(F − t).
R3 (a=2). The equation is F p² − G(p+1) = 6, i.e. (D r − s)p² − s(r+1)(p+1) = 6.
   Equivalently r = (s(p²+p+1)+6)/(D p² − s p − s), and F·(D p² − s p − s) = s(s+D)(p+1) + 6D.
   So the quadratic den(p) = Dp² − sp − s divides the linear R(p) = s(s+D)(p+1) + 6D, with quotient F.
R4 (a=2). The discriminant condition: Δ = G² + 4FG + 24F must be a square y², and then p = (G+y)/(2F).
   Equivalently t(G + 2F − t) = F(F − 6), with 2t = G + 2F − y.
   As a conic in t: y² = Q t² + 4DC t + 36D², where Q = s(s+4D) = (s+2D)² − (2D)² and C = s² + sD + 3s + 6D.
   It has the rational point (t, y) = (0, 6D), which is the F=6 family. All rational points are
   t = 4D(C − 3m)/(m² − Q) for rational slopes m = (y − 6D)/t.
Sizes (b=1): p ranges over ~(0.75 p0, ~s²/D), t over [1, ~D/2·(1+o(1))], F over [1, ~s].
   r − s/D ≈ s²/(D² p), so small r-offsets correspond to huge p.

## Approaches tried, and why each fails as a finite cover (honest)
- Enumerating t (per R1/R4, a quadratic in r per t): t runs to about 1e44 for b=1, worse than the ~1e17 r-range.
- Enumerating F (R3, a quadratic in p per F): F runs to about 1e61. Worse.
- Per-r divisor problem (t | F(F−6)): needs factoring a ~120-digit number per r. Worse than the exact root solve.
- Legendre / continued-fraction convergent criterion for Z² − 4Q Y² = N1 (Z = 2Qr + B): |N1| ≈ 16 s⁴ ≫ √Q.
  So the solutions are not convergents of √Q, and there is no CF shortcut.
- Generalized Pell z² − Q w² = N via LMM: needs the fundamental unit of Z[√Q], Q ≈ 1e122 (b=1).
  The regulator is generically ~√Q, so the period is too long to compute. Not finite in practice.
- Coppersmith / Coron bivariate on y² − Δ(r): needs XY < W^{1/3} ≈ 1e52, but XY ≈ 1e17·1e78 = 1e95. Fails by far.
- CRT restriction from R1+R2: r ≡ −1 − 6/s (mod p) and r ≡ (s+6)/D (mod (p+1)/g).
  So r is the least residue mod p(p+1) ≥ p0², and must be < 2.1e17. That is a density statement, not a finite cover: p still ranges to ~1e39+.

## Next ideas (not yet done)
- Use Q = c² − (2D)² (c = s+2D) to factor the conic over Z: (y − c t)(y + c t) = 4D(Ct + 9D − Dt²).
  Look for a size split where one factor is provably small and enumerable.
- Exploit N1 (all b) and the extra arithmetic restrictions: r ≡ 1 (mod 3) for a singleton (N1),
  v3 and gcd(P, σP) = 3 conditions on σ(p^a), and M ≡ M0_b (mod L_b) with M = p^a r (R1/R2 congruences).
- Lattice on (r, t) using both p | G+6 and σ(p^{a−1}) | F−6 simultaneously (two unknown moduli). No bound proven yet.

## 4:40 AM ET — K-reduction (all a, all branches)
E_a(p) := 2A p^a − sσ(p^a) = D p^a − sσ(p^{a−1}) (same E as I1).
Eliminating r: t·E_a(p) = N(p) := s(s+D+6) − 6D(p−1) = N0 − 6Dp, with N0 = s(s+D+6) + 6D.
So 6Dp ≡ N0 (mod E). Substituting into (6D)^a·E(p) gives E_a(p) | K_{b,a} := D N0^a − s Σ_{j<a} N0^j (6D)^{a−j}
  = D(2A N0^a + 6(6D)^a)/(2A+6)   [fixed nonzero integer].
=> For each (b,a), solutions inject into divisors of K_{b,a} (E is increasing for p > 2A/D; the B1 candidate is handled separately).
   A FINITE cover in principle. The gap is the complete factorization of K_{b,a} (b=1,a=2: ~288 digits).
Test plan: p28r_K.py does a bounded partial factorization. If the cofactor is 1 or a prime (or a prime power), (b,a) closes by enumerating divisors.

## ~5:10 AM ET — BREAKTHROUGH: certified complete per-(b,a) cover (p28r_hg.py, hg2.py)
The K-reduction plus Howgrave-Graham on f(p) = 6Dp − N0 modulo K1 works because E1 ≥ E/Kbad, and Kbad is tiny (g1 = gcd(D, s(s+6)) = 6 for b ∈ {1,4,6,9,10,40}).
Lemma: a prime q | gcd(E,D) ⇒ q | tE = N0 − 6Dp ≡ s(s+6) (mod D) ⇒ q | g1.
- p range: [ceil(2A/D)−1, p_max], where p_max^{a−1}·j(p_max) < N0. It is empty from some a on, giving an independent bound on a.
- b=1: a = 2..5 certified, 0 candidates, and a ≥ 6 is empty ⇒ **P28 closed for b=1** (both branches, all a).
- b=4: a = 2..8 certified, 0 candidates; a ≥ 9 empty ⇒ **closed for b=4**.
- Planted controls (plant_b1.jsonl): 11/11 valid plants found. Invalid plants (δ < p^{a−1}j/Kbad, unreachable by a real solution) are flagged as such.
- Hypotheses: p > 5, F ≠ 6 (P27 core1 gives D ∤ s+6 for b ≤ 400), p and r fresh, and t ≥ 1 (shown in solve_R v2 docstring).
Running: b ≤ 40 admissible, in hg.jsonl.

## 5:56 AM ET checkpoint
Closed: b = 1, 4, 6, 9, 10, 12. b=13 has a = 2..12 done; a=13 is running (PID 2101771, timeout ~6:04 AM ET); a = 13..15 pending.
Resume with `p28r_hg.py 13 13 hg.jsonl`.
06:08 ET: b=13 job killed by timeout during a=14 (no record). Tail rerun: p28r_hg.py 13 14 (est <0.5 core-h).
06:31 ET: b=13 CLOSED (a=14,15 certified, a=16 empty).

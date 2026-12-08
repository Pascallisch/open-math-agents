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

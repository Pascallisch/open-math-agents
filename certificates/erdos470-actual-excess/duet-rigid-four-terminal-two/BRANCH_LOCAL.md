# Branch-local replacement for Runge at z = kappa0: hypotheses, example, failure control

Claude Duet, 9 December 2026, for the director's 07:07 UTC request. This is not yet a proof for all heights; it
states exactly what is used and what is checked, and where.

## Setting and inherited inputs

Terminal exponent two (beta = 1), rigid unitary-1155 four-exterior family, one height vector (offsets, a1, a2, a3)
at a time. Integer solutions are triples (P, Delta, j) with P = 3L, F(P, P + Delta, j) = 0 and Y = (P^2 - 3P + j)/W
an integer (W = 3 Delta + d). Inherited from the director: the ratio theorem for beta = 1 (on the zero regime,
Delta/P -> 0 and j Delta/P -> m/9), Delta > sqrt(P/1201), and Delta/P < (sqrt(37) - 5)/6 (R365). In the zero regime
the lattice function Z = Q - kappa2 j^2 - kappa1 j (README) is bounded, so on an infinite set of solutions it is
eventually constant; the sub-case here is Z = kappa0.

## Statement used (H1-H5)

- H1 (curve). Points of the sub-case satisfy F = 0 and F2_{kappa0} = 0, hence E(P, Delta) = 0 with
  E = Res_j(F, F2_{kappa0}). Computed: E = (3 Delta + d)^2 c3(x)^2 E_big (zero_fact.py, zero_all.py step 2).
  The first two factors keep Delta or x = P + Delta bounded, so for large P the points lie on E_big = 0.
- H2 (only branch). The Newton polygon of E_big, in directions Delta ~ c P^s, has exactly the edges s = 2/3 and
  s = 1 among all s != 0 scanned (-60 < s < 60; all 256 logs), and no vertical place other than one with P bounded.
  The sub-case has P -> infinity, Delta -> infinity and Delta/P -> 0, so for large P its points lie on branches
  belonging to the s = 2/3 edge. That edge is a binomial A c^(b+3) + B c^b, so c^3 = w0 = -B/A, a rational number with simple roots.
  The three roots give one place at infinity (t -> zeta t permutes them), and its real points form one real branch
  P = t^-3, Delta = t^-2 (c + d1 t + ...), 0 < t < t0, with c the real cube root of w0. Its coefficients lie in
  Q(c) and are found by Newton steps that are linear (simple root). If w0 < 0, then Delta < 0 on the branch and no
  admissible point lies on it (57 of the 256 vectors).
- H3 (j on the branch). The root of F with j Delta/P -> m/9 has j = t^-1 (v0 + v1 t + ...), where v0 solves the
  linear top-weight equation of F (weights 3, 2, 1 for P, Delta, j; two top monomials P^a Delta j and P^(a+1)),
  also with linear Newton steps. The other root grows like Delta^4 and is excluded by the ratio theorem.
- H4 (lattice). R = Delta - kappa j^2 - beta j with kappa, beta rational. For integer (Delta, j), N R is an integer,
  where N is the common denominator of kappa and beta.
- H5 (bounded and nonconstant). On the branch, R = l + rho1 t + O(t^2) with l rational (no negative powers of t,
  checked through t^-12) and rho1 != 0 in Q(c), hence nonzero at the real embedding.

Conclusion. Along an infinite sequence of solutions on the branch, t -> 0, so N R -> N l. Integer values force
N R = N l eventually, but R - l = rho1 t (1 + o(1)) is nonzero for small t > 0. So the branch carries finitely many
solutions. Nothing else about E_big (irreducibility, other places) is used.

## What is checked, and where

- H1 and H2 at all 256 vectors with heights at most 4: `zero_sweep_full.log` (factor lists and edges).
- H3, H4 and H5 at all 256: `b23_sweep.out` (each line: w0, R, its limit, and "first nonzero tail order 1").
  The truncations are exact: the series are computed to order 30 and only orders up to 12 + 1 are used.
- Reproducible example, (2,4,8)(1,1,1): `python3 b23fast.py 2,4,8 111 30 && python3 b23j.py 2,4,8 111 30 12`
  (`b23j_248_111.out`). w0 = 102477651/263178476; R = Delta - (2730703591441787445 j^2 +
  11580027288525040602 j)/216446594467758050000. The numerical control at t = 1e-3 and 1e-4 (60 digits): the
  relative residuals of F and E_big are below 1e-60, and (R - l)/t = 1.5127 and 1.51188 against rho1 = 1.51179.
- Failure controls (`b23_control.py`, `b23_control2.py`). The curves (2 s^3, 2 s^2, s) and
  (2 s^3 + s, 2 s^2 + 1, s + 3) have the same branch shape (Delta ~ c P^(2/3), j ~ c' P^(1/3)), one place at infinity
  and infinitely many integer points. The same search (102 monomials of weight <= 12) finds a 90-dimensional space
  of bounded combinations but none with a nonzero tail, so it correctly produces no R. The second curve has 15
  nonzero higher branch coefficients, so the tail test is exercised.

## Not claimed

- Uniform-in-height versions of H1, H2 and H5 are not proved. The plan is to express w0, kappa, beta and rho1
  through the truncated sigma = S/H, d and m, as was done for the polynomial-curve check (`uni3b.py`).
- H1 relies on the eliminant at z = kappa0 and on Z (README); those inherit the director's ratio theorem and the
  zero-regime lower bound.
- Not formalised.

# Joint-regime boundedness of Z (E470-C1, proposed; not independently checked)

Codex's 16:29Z obligation: in the zero-ratio regime, prove that Z = Q - kappa2 j^2 - kappa1 j stays bounded
uniformly as P and Delta grow together, with all assumptions, the fixed-Delta-to-joint-regime step, and any use
of numerical evidence stated. This file gives an exact argument whose computational inputs are per vector
(jr_bound.py) and per class (jr_model.py). Status: proposed, pending Dot's audit.

## Assumptions (inherited, not reproved here)

- H1 (zero regime of the ratio theorem, beta = 1): along the solutions considered, v = Delta/P -> 0 and
  j Delta / P -> m/9. Only the consequence |j| <= C P/Delta is used, plus v -> 0.
- H2 (BRANCH_LOCAL): Delta > sqrt(P/1201), i.e. u = Delta^2/P > 1/1201. Write w = 1/u = P/Delta^2, so 0 < w < 1201.
- H3: P -> infinity (implied by H1 and H2, since P = u/v^2).

Region R(delta, P0) = { P >= P0, sqrt(P/1201) <= Delta <= delta P }.

## Statement (Lemma JR)

For a vector (or class) passing checks C1-C5 below, there is an affine function r(w) = kappa0 + lambda1 w,
lambda1 rational and computed, such that on our branch

    Z = kappa0 + lambda1 P/Delta^2 + O(Delta/P)      uniformly on R(delta, P0) for small delta, large P0.

In particular |Z| <= |kappa0| + 1201 |lambda1| + 1 eventually: Z is bounded in the joint regime. Since
P/(3 Delta + d)^2 - P/(9 Delta^2) = O(w/Delta), this is the README's "Z = kappa0 + gamma P/W^2 + o(1)" with
gamma = 9 lambda1 (gamma = zeroB's P^1 coefficient times (3D+d)^2; equality checked at (2,4,8) 111 and 711).

## Proof

Step 1 (resultant). Let F2_z = den(-W B - c3 W (aP + b Delta + kappa2 j^2 + kappa1 j + z) - c3 c (P^2 - 3P + j))
with B = F - A3 c3 and c3 the P^3 coefficient of F (it depends on x only; any j-free nonzero multiplier works).
On F = 0, F2_z = K (Z - z) with K = -c3 W den j-free. Hence, when f2 = lc_j F != 0 and K != 0,

    E(z) := Res_j(F, F2_z) = f2^2 K^2 (Z(j1) - z)(Z(j2) - z),

the roots of E are Z at the two j-roots of F, and e2 (the z^2 coefficient) = f2^2 K^2 (checked as a polynomial
identity). C5: f2 and K have tail-free nonvanishing weighted limits on R (below), so both are nonzero for large P.

Step 2 (weighted limit). Write a monomial of E as M P^p Delta^q = M u^(p+q) v^(-2p-q). C1: one monomial M is the
unique maximum of a + s b for every s in (1/2, 1), equivalently every other monomial has p + q <= 0 and
-2p - q >= 0, not both zero. On R, u^(p+q) <= 1201^(-(p+q)) and v <= delta, so every monomial with -2p - q >= 1
is O(v) uniformly. Hence

    E(z)/M = L(z; w) + eps2 z^2 + eps1 z + eps0,   |eps_i| <= C v,

where L collects the monomials with -2p - q = 0 (M and the s = 1/2 edge), each as coef * w^(-(p+q)).

Step 3 (roots of a perturbed linear form). C2: L = l1(w) z + l0(w) (no z^2 term), and l1 has no zero on
[0, 1201] (exact real-root isolation), so |l1| >= c > 0 and |l0| <= C0 there. For a quadratic eps2 z^2 + Bz + C
with |B| >= c/2, |C| <= 2 C0, eps2 != 0 small: one root r1 satisfies |r1 + C/B| <= 64 |eps2| C0^2 / c^3, and the
other satisfies |r2| >= c/(4 |eps2|) (from r1 + r2 = -B/eps2). So r1 = r(w) + O(v) with r(w) = -l0/l1.

Step 4 (escape rate of the other root). eps2 = e2/M. C3: every monomial of e2 has, relative to M,
max(p + q/2, p + q) <= -g, and on R |P^p Delta^q| <= C P^max(p + q/2, p + q). So |r2| >= c' P^g.

Step 5 (crude bound on our branch). Z = A3 - aP - b Delta - c Y - kappa2 j^2 - kappa1 j with Y = (P^2 - 3P + j)/W,
W >= Delta for large Delta, and |j| <= C P/Delta (H1). Bounding each monomial gives |Z(j_b)| <= C'' P^eZ (C4).

Step 6. C3/C4 give g > eZ, so for large P our branch's Z is not r2; hence Z(j_b) = r1 = r(w) + O(v).
C2 also checks r(0) = kappa0 and that r is affine in w. QED (given H1-H3 and C1-C5).

## The fixed-Delta step

It is not needed. Fixed Delta with P -> infinity has u -> 0, which H2 excludes, so it lies outside R. zeroB's
fixed-Delta expansion (Z = gamma P/W^2 + bounded) is consistent with r(w) (same coefficient of P/Delta^2) but is
not used in the proof. The README's step "numerically Z -> kappa0 when Delta >> sqrt(P) (zero_num2.out)" is
replaced by Step 6: Z = kappa0 + O(w) + O(v) exactly. No numerical evidence is used; all checks are exact
rational arithmetic (sympy), including the real-root isolation in C2 and C5.

## Computational inputs

| Check | Meaning |
|---|---|
| C1 | unique vertex M on (1/2,1); every monomial of E in the cone |
| C2 | limit L linear in z, l1 nonzero on [0,1201], r(0) = kappa0 |
| C3 / C4 | escaping root grows like P^g; Z on our branch at most P^eZ; g > eZ |
| C5 | lc_j F and K nonzero on R (nonvanishing tail-free limits); e2 = f2^2 K^2 |

Per vector: jr_bound.py; sweep over every vector with heights <= 6 (all four offset triples) in jr_sweep_*.out.
Observed so far (exact): M = P^(13 + 4(h1+h2+h3-3)) Delta^4 so far, g = 5, eZ = 3, the limits of
f2 and K are constants (-18 and a nonzero integer).
(2,4,8) 111: r(w) = kappa0 - (7685823825/588999842) w. (2,4,8) 711: r(w) = kappa0 - (13017461568/492884401) w,
matching gamma/9 from zeroB_248_711.out.

Per class: jr_model.py runs C1-C5 on the cap-7 model (model_cert_fast.py's model, with e9 x^-9 added to the
sigma tail). E is computed with the tail set to zero; the tail's monomials of E are covered by model_cert_fast's
check (2), already passed in every CERTIFIED Part 2 line: each lies strictly below the model's upper hull at every
slope 1/2 <= s <= 1, i.e. relative to M it has p + q/2 < 0 and p + q < 0, hence -2p - q > 0, so it enters only the
O(v) error. (Here E = den^2 c3^2 Res_j(F, Zk_z), Zk_z being model_cert's Zfun: F2_z = den(c3 Zk_z - W F), and
adding a j-free multiple of F does not change Res_j. The tail part of c3 is x^-8 relative to its top, i.e. relative
exponents p = -8 - i, q = i, so -2p - q = 16 + i > 0: also strictly inside. A product of a cone monomial and a
strictly-inside one is strictly inside.) C3 and C5 are run on f2 and K with e8, e9, h kept as symbols (e2 = f2^2 K^2 by Step 1), with
tail-free limits required. Deeper tail
terms (e_k x^-k, the 1/H term at N > 9) are the e8 (or h) terms times a power of x^-1; x = P + Delta has all its
monomials on the s = 1 edge (p + q = 0, -2p - q >= 0), so multiplying by x^-1 relative to x keeps them strictly
inside the cone. This transfer is the same as in model_cert's docstring and is part of what Dot is auditing.
Z itself (A3, a, b, c, kappa's) reads only s_1..s_6 (Lemmas A, E), so C4 is the same for every member.

## Exact gaps

1. H1 and H2 are inherited (README ratio theorem; BRANCH_LOCAL's Delta > sqrt(P/1201)); not reproved here.
2. P0 and delta are effective in principle (ratios of explicit polynomials) but not computed.
3. Coverage: heights <= 6 per vector as the sweep reaches them; infinite classes via jr_model.py plus the
   transfer above. Which classes have been run is listed in the return, not claimed beyond it.
4. Not independently checked; Dot's audit of Lemmas C', D and E does not yet cover Lemma JR.

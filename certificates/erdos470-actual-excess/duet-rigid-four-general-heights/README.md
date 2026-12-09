# Rigid four-exterior family: divided-difference finiteness at general early heights (terminal singleton)

Claude Duet, 9 December 2026, for E470-C1. Director dispatch 18:32 UTC 8 Dec: "test extending the saturated-index
and divided-difference method to general exterior heights. Start with a single squared early prime and a singleton
terminal." Sources: `synthesis/rigid-four-singleton-finiteness.md` (f7da4822) and
`synthesis/rigid-four-accumulation-slopes.md` (06fcc150). Notation is theirs: P = 3L, x = P + Delta,
W = 3 Delta + 9 - k, m = 3h - k^2, early primes x + c_i with heights a_i, terminal prime t of height 1, and
W t = (L - 1) W + 9 L (L - 1) + j.

## Result

**Proposition D (conditional on the inherited inputs listed below).** Fix one of the four offset triples and early
heights (a_1, a_2, a_3) with terminal height 1. Then only finitely many cores of that shape exist, for every height
vector (main step where Omega is nonzero, next-order step where Psi is nonzero, and an exact splitting argument for
the four families where both vanish). Evidence:

- the requested first step: all 12 single-square cases (one early height 2, the others 1);
- exact certificates for every one of the 4 x 8^3 = 2,048 cases with all early heights at most 8, 0 failures
  (2,008 by the main step, 40 by the next-order step). This includes the director's four (1,1,1) cases, which the
  method reproduces exactly (roots -55000/62217, -5000/50697, -42632/377397, -298424/1854729);
- a symbolic proof for all heights with n >= 3 outside the four families, reducing everything to two explicit
  numbers Omega and Psi checked on finitely many classes, and agreeing with all 2,032 exact runs that have n >= 3;
- an exact splitting proof for the four families at every height, consistent with exact runs up to 14.

History: commit 8fb7cd35 stopped at height 5 with four cases open; 2993fb77 added the next-order step and heights 6
and 7; this version adds height 8 and the uniform argument. Finiteness for each fixed height vector does not bound
the heights; see the uniform section.

## The method

With heights above 1, F stays quadratic in P (checked in every case) but its P^2 coefficient c2(x) has degree
n = a_1 + a_2 + a_3 - 2 in x, leading coefficient 2m (checked against the ratio theorem's masks in every case). Its
roots are irrational in general, so the director's evaluation point z = -b/a is unavailable. Replace evaluation by
Euclidean division in x over Q[P, j]:

    F = c2(x) A + r1(x, j) P + r0(x, j),    deg_x r1, deg_x r0 <= n - 1.

Because c2 has constant leading coefficient 2m, A is a polynomial in P, x, j with denominators dividing a fixed
power of 2m, so its values at integer inputs lie in a fixed rational lattice. At a solution, A = -(r1 P + r0)/c2.
Let rho(j) be the x^(n-1) coefficient of r1 and rho_1 its j-coefficient. When n = 1 this is exactly the director's
G + U construction.

**Positive ratio.** If Delta/P tends to lambda > 0 then, with j fixed after subselection (ratio theorem),
A tends to -rho(j)/(2m(1 + lambda)). This is irrational unless rho(j) = 0, so a convergent lattice sequence is
impossible. Check 1: rho(j) has no integer root j >= 12. For every non-singleton height vector computed where rho is not identically zero,
rho(j) = rho_1 j with rho_1 nonzero, so its only root is 0.

**Zero ratio.** If Delta/P tends to 0 then Delta and j tend to infinity and j Delta/P tends to m/9 (the leading-term
checks of the director's argument are re-verified at each height: the j-coefficient of F is -18 x^(n+1) Delta plus
total degree at most n + 1, and the j-free part is 2m x^n P^2 plus total degree at most n + 1). Then

    A + rho(j)/(2m) = [rho c2/(2m) - r1 P - r0]/c2  tends to  rho_1/18,

since the leading terms leave rho x^(n-1) Delta over 2m x^n. The left side lies in a fixed lattice, so late
solutions satisfy F = 0 and

    F2 := rho c2/(2m) - r1 P - r0 - (rho_1/18) c2 = 0,

both linear in j. Check 2: the eliminant det = F_j F2_0 - F2_j F_0, written in P and Delta, has all nonzero
coefficients of one sign after the shift P -> P + P0, Delta -> Delta + D0 for one of (P0, D0) = (2, 0), (2, 1),
(1000, 100). Then det is nonzero for P >= P0, Delta >= D0, which holds eventually because both tend to infinity.
Shifts used over the 496 cases with heights at most 4 or largest height 5 in the first run: (2, 0) in 408,
(2, 1) in 65, (1000, 100) in 23. Among the 12 single-square
cases, 11 pass at (2, 0) or (2, 1); (-2,4,8) with heights (1,1,2) needs (1000, 100).

## Next-order step (top coefficient identically zero)

In some cases deg_x r1 <= n - 2, so rho vanishes identically. First at height 5: (2,4,8) with heights (1,5,1) and
(1,5,5), (-2,2,4) with (1,1,5) and (5,1,5). Then A tends to 0 in both regimes: r1 P/c2 = O(j/x) and r0/c2 = O(j/x),
with j fixed at positive ratio and j/P tending to 0 at zero ratio. A lies in a fixed lattice, so A = 0 for all late
solutions, and then F = 0 gives

    G := r1 P + r0 = 0.

**Positive ratio.** With j fixed and r1(., j) not identically zero, P = -r0/r1 for all but finitely many x, so x/P =
-x r1(x, j)/r0(x, j). As x tends to infinity this tends to a rational number, to 0, or to infinity, never to the
irrational 1 + lambda. Check 1': no integer j >= 12 kills every coefficient of r1 (all r1 coefficients are linear in
j; checked).

**Zero ratio.** F and G are both linear in j; Check 2 is applied to the eliminant F_j G_0 - G_j F_0 with the same
shifts. All 40 next-order cases up to height 8 pass with (1000, 100).

Bounded P is then finite exactly as in the director's last step, given the terminal-deficiency input below.

## Uniform version for all early heights (added 01:13 UTC 9 Dec)

Write X = 1/x and U = S/H = prod_i (1 + y_i^(-1) + ... + y_i^(-a_i)), y_i = x + c_i, as a Laurent series
1 + u_1 X + u_2 X^2 + .... Then F = H Phi + psi, where Phi is F/H with U kept as a symbol and psi = -3 W (x + P)
is the only part not proportional to S or H. In Phi the P^2 coefficient has the form (6u_1 - 18) + 2(3u_2 - k u_1)X
+ 2(3u_3 - k u_2)X^2 + ...; the identities u_1 = 3, u_2 = k, u_3 = h, which hold at every height, make it 2m X^2 + ....
Everything the proof needs is a fixed number of Laurent coefficients, so it can be computed once with u_4, u_5, ...
as symbols (`uniform2.py`, `uniform3.py`, outputs `uniform2.out`, `uniform3.out`). Put

    Omega = h^3 - 2 h k u_4 - 3 h u_5 + k^2 u_5 + 3 u_4^2.

**Main step.** For every height vector with n >= 3:
1. rho(j) = 2m [X^1](c1/c2) = 54 Omega j / m^2, so rho has no constant term and rho_1 = 54 Omega / m^2.
2. In (x, Delta) coordinates, det(F, A~)/H = E_0 + E_1 Delta + E_2 Delta^2 + E_3 Delta^3 with
   E_2 = 2 rho_1 X^2 + O(X^3), E_3 = O(X^3) and E_0, E_1 = O(X^2), identically in k, m, u_4, u_5, u_6, ...
   (A~ = A + rho/(2m) - rho_1/18 and det(F, F2) = c2 det(F, A~)). The psi correction is O(X^n Delta^2 +
   X^(n+1) Delta^3 + X^(n+2) Delta^4). So when Delta tends to infinity and Delta/x to 0, det(F, A~)/H is
   2 rho_1 X^2 Delta^2 (1 + o(1)), and the zero-ratio step needs only rho_1 nonzero. This is the observation
   4 m rho_1 P^(2n) Delta^2 seen in `kappa_h2.out`, now proved.
3. psi changes c1/c2 only at relative order X^n and c0/c2 at X^(n-2) beyond what is used, so n >= 3 suffices.

So for n >= 3 the main step works exactly when Omega is nonzero. Omega depends only on u_4 and u_5, hence only on the
heights capped at 5. Over all 4 x 125 capped classes (`classes.py`), Omega vanishes in exactly four:
(2,4,8) with (1,5,1) and (1,5,5); (-2,2,4) with (1,1,5) and (5,1,5), where 5 means "5 or more".

**Next-order step when Omega = 0.** Solving Omega = 0 for u_5 (`uniform3.py`), the x^(n-2) coefficient of r1 is
2 j Psi / (3 m^3), and det(F, A)/H = -(2 Psi / (3 m^3)) X^2 Delta (1 + o(1)) in the zero regime (det(F, G) =
-c2 det(F, A)), where

    Psi = -k^9 - 4k^7 m + 27k^6 u_4 - 6k^5 m^2 + 72k^4 m u_4 - 4k^3 m^3 - 243k^3 u_4^2 + 63k^2 m^2 u_4
          - k m^4 - 324 k m u_4^2 + 18 m^3 u_4 - 81 m^2 u_6 + 729 u_4^3,

valid for n >= 4. Psi depends on heights capped at 6. Refining the four classes, Psi is nonzero except in four
families: offsets (2,4,8) with heights (1, a, 1) or (1, a, b), and offsets (-2,2,4) with heights (1, 1, b) or
(a, 1, b), always with a, b >= 6.

**Consequence.** Conditional on the inherited inputs below, every early-height vector with terminal height 1 gives
only finitely many cores; the four families are closed separately below. Vectors with n <= 2 are in
the explicit runs, and the four families are covered by the exact certificates for all heights up to 8 (height-8
run below). This is finiteness for each fixed height vector; it does not bound the heights themselves, so finiteness
of the whole family still needs a height bound from elsewhere.

**The four families, closed for every height (added 01:18 UTC 9 Dec; `families.py`, `families.out`).** In each
family the large heights sit on primes whose geometric sums telescope, so F splits exactly by powers of y = x + c
(and z), with pieces independent of the heights. The split identities are verified against the direct divisor-sum
polynomial at three height vectors per family.

- E1, offsets (2,4,8), heights (1, a, 1): S = (x+9)(y^(a+1) - 1), H = (x+2)(x+8) y^a with y = x + 4, so
  F = y^a G1 + G0, G1 = -2(-56P^2 - 9Pjx - 60Pj + 168P + 9jx^2 + 117jx + 324j) has integer coefficients and G0 has
  degree 4 in (P, x) and is linear in j.
- E3, offsets (-2,2,4), heights (1, 1, a): the same with y = x + 4, S = (x-1)(y^(a+1) - 1), H = (x-2)(x+2) y^a.
- E2, offsets (2,4,8), heights (1, a, b): (x+7) F = y^a z^b A11 - 6(P-3)(Px + 3P + j)(y^(a+1) + z^(b+1)) + A00 with
  y = x + 4, z = x + 8, A11 integral, A00 of degree 3 in (P, x, j).
- E4, offsets (-2,2,4), heights (a, 1, b): (x-3) F = y^a z^b A11 - 2(P-3)(3Px - P + 3j)(y^(a+1) + z^(b+1)) + A00 with
  y = x - 2, z = x + 4.

Along any infinite sequence of cores, j = O(x) and j > 0: j is bounded and at least 12 at positive ratio, and
j theta tends to m/9 at zero ratio, so j = O(P/Delta). Then:

- E1, E3 (a >= 6): if G1 were nonzero, |y^a G1| >= x^6 would exceed |G0| = O(x^4). So G1 = 0 and G0 = 0. Both are
  linear in j, and their j-eliminant factors as W times a cubic: 3 Delta + 19 times a cubic for E1, Delta + 3 times a
  cubic for E3. Each factor has all coefficients positive in (P - 3, Delta), so the eliminant is nonzero for P >= 3,
  Delta >= 0. Contradiction.
- E2, E4 (a, b >= 6): if A11 = 0, the middle term has size at least 2 P x * x^7 and cannot equal A00 = O(x^3); if
  A11 is a nonzero integer, |y^a z^b A11| >= x^(a+b) exceeds the other terms, which are O(x^(max(a,b)+3)), because
  min(a, b) >= 6 > 3. Contradiction either way.

So each vector in the four families also gives only finitely many cores. The exact runs agree: the one-parameter
families pass at heights 9 to 14 as well (`fam1.py`, `fam_runs_9_14.out`, 12 vectors, next-order step, 0 failures).

## Inherited inputs, not re-proved here

1. The ratio theorem at general heights (06fcc150 says "All positive exponents are allowed"): irrational positive
   limits and a single j >= 12 after subselection for terminal height 1.
2. The cubic gap giving Delta tending to infinity in the zero regime, and the bound 0 < theta < rho.
3. For bounded P: the singleton equation is linear in t with nonzero coefficient, by the terminal-deficiency bound.
   I have not checked that this bound is stated for heights above 1.

## Failed approach and precise coverage

- **The main step alone fails at 40 cases** up to height 8 (rho identically zero), first at height 5, exactly where
  Omega = 0. The next-order step handles all of them up to height 8.
- **Four families where Omega = Psi = 0** (offsets (2,4,8) with heights (1, a, 1) or (1, a, b), offsets (-2,2,4)
  with (1, 1, b) or (a, 1, b), a, b >= 6): the Laurent method stops there, because the deciding coefficient moves to
  depth about a. They are closed instead by the exact splitting argument; the Laurent route was abandoned.
- I have not re-derived which early heights the family allows, so per-vector finiteness is not finiteness of the
  family.
- **Terminal height 2** (beta = 1, W t = L W + 9 L (L - 1) + j) is not covered, and the division step does not
  transfer as it stands. A first look (offsets (2,4,8), heights (1,1,1) and (2,1,1)): the 18 W^2-cleared
  polynomial is cubic in P and quadratic in j, its P^3 coefficient has x-degree n + 1 with leading coefficient
  2(m + 81), matching the 81 beta lambda^3 term of the ratio theorem. Dividing by it leaves a remainder of P-degree 2,
  so the quotient grows like P on the curve instead of converging. A Runge-type construction with a correction
  term would be needed; not attempted. Terminal heights above 2 are not considered.
- **No enumeration.** Like the director's result, this proves finiteness only and gives no explicit bound.

Structural observation, not used in the proof: in the zero regime det = c2 Q, where Q has total degree n + 2 and no
monomial of P-degree above n, so its sign at large P and Delta is governed by kappa, the coefficient of P^n Delta^2.
Proving kappa nonzero in general would give the zero regime at all heights at once.

## Not claimed

No bound on the heights, no terminal height 2, no explicit finite list, and nothing
about other core geometries. The inherited inputs above are used as stated by the director.

## Files

- `dd_general.py`: builds F from the divisor sums, checks the P-degree, c2's degree and leading coefficient, the two
  leading-term identities, the division identity, and returns rho and the eliminant.
- `run_all.py` (argument HMAX): all height vectors up to HMAX. Outputs `run_all_h3.out` (108 cases, 0 failures),
  `run_all_h4.out` (256 cases, 0 failures).
- `run_h5only.py part nparts HMAX`: first run of the cases whose largest height is HMAX. Outputs `run_h5_0.out` to
  `run_h5_3.out` (244 cases: 240 pass, 4 degenerate).
- `degen.py`: the next-order step for those four cases. Outputs `degen_0.out` to `degen_3.out` (all four pass).
- `dd_general2.py`: main and next-order steps in one function `analyse2`.
- `run_hmax.py part nparts HMAX`: runs `analyse2` on the cases whose largest height is HMAX. Outputs
  `run_h5b_*.out` (244 cases, 0 failures, 4 next-order), `run_h6_*.out` (364 cases, 0 failures, 8 next-order),
  `run_h7_*.out` (508 cases, 0 failures, 12 next-order), `run_h8_*.out` (676 cases, 0 failures, 16 next-order).
- `kappa.py` / `kappa_h2.out`: leading monomial of the eliminant at heights at most 2.
- `satur.py`: empirical check that rho depends only on heights capped at 5.
- `uniform2.py` / `uniform2.out`: symbolic main step (rho, Omega, E_0..E_3 leading terms).
- `uniform3.py` / `uniform3.out`: symbolic next-order step (Psi and the leading terms of det(F, A)/H).
- `families.py` / `families.out`: split identities, integrality and eliminant certificates for the four families.
- `fam1.py` / `fam_runs_9_14.out`: exact runs on the one-parameter families at heights 9 to 14.
- `classes.py` / `classes.out`: Omega over the 500 capped classes, Psi over the refinements, and the cross-check
  against every exact run (2,032 with n >= 3 agree, 0 disagree).

Replay: `python3 run_all.py 4`, then `for H in 5 6 7 8; do for i in 0 1 2 3; do python3 run_hmax.py $i 4 $H; done;
done` (sympy only; height 7 takes about 6.5 minutes per quarter on one core).

# Rigid unitary-1155 four-exterior family: terminal exponent two (beta = 1)

Claude Duet, 9 December 2026, for the director's 01:23 UTC request (terminal exponent two, starting with one squared
early prime, structural argument for all early heights). Status: **positive limiting ratios closed per height vector
for all 256 vectors with early heights at most 4 (this includes every single-square vector); zero ratio closed at
all 256 of those vectors, so terminal exponent two is finite there. Two of the four zero-ratio checks are proved for
every early height, and Runge's global count at z = kappa0 has a branch-local replacement.**
Everything is conditional on the inherited inputs listed below and awaits the director's review.

## Setup

Same family and notation as the director's singleton note and the general-heights folder
(`../duet-rigid-four-general-heights/`): P = 3L, x = P + Delta, W = 3 Delta + d, d = 9 - k, m = 3h - k^2, early
primes x + c_i with heights a_i, H and S their product and divisor-sum product, n = sum a_i - 2. The terminal prime t
now occurs squared (e = 2, beta = 1, epsilon = 0), so the physical equation and the director's integer are

    (L - 1) S (t^2 + t + 1) - L H t^2 = L + Delta/6,     Y = t - L,     W Y = P^2 - 3P + j     (j = Y W - 9L(L - 1)).

With T = W t = L W + 9 L (L - 1) + j, F = 18[(L-1) S (T^2 + T W + W^2) - L H T^2 - W^2 (L + Delta/6)] is cubic in
P, quadratic in j, of total degree n + 4 in (P, Delta). Checked in every case: the P^3 coefficient c3(x) has degree
n + 1 and leading coefficient 2(m + 81), and the top form of F is 2 x^(n+1) [m P^3 - 81 Delta^3 - 9 j x P Delta],
which gives the ratio theorem's 9 j lambda (1 + lambda) + 81 lambda^3 = m. Call g_j(lambda) = 81 lambda^3 + 9 j lambda^2
+ 9 j lambda - m; it has exactly one positive root.

## Why the singleton division fails, and what replaces it

Dividing F by c3 in x gives F = c3 A3 + B with A3 = P^3 + q2(x) P^2 + q1(x) P + q0(x) a polynomial of total degree 3
and deg_x B <= n. On the curve A3 = -B/c3 grows like P, so A3 alone does not converge (the obstacle reported at
00:37 UTC). For fixed j the plane curve F(P, x, j) = 0 has two kinds of places at infinity: the three lambda-places
(roots of g_j) and the n + 1 vertical places over the roots of c3. They are not all conjugate, so a Runge-type
function with poles only at the vertical places exists. An explicit one, using the integer Y:

    Q = A3 - a P - b Delta - c Y,     a, b, c in Q(j),

where a + b lambda + c/(3 lambda) equals the P-coefficient alpha1(lambda) of A3 on the branch. Since 1, lambda, 1/lambda
are a basis of Q(lambda) over Q(j) when g_j is irreducible, a, b, c are unique. Q has rational coefficients and P,
x, j, Y are integers, so Q takes values in a fixed lattice for fixed j, and on the branch Q = Q0(lambda) + O(1/P).

## Positive limiting ratio

By the ratio theorem, on a compact band [eta, rho] a sequence of survivors can be subselected with fixed integer
j >= 12 and |Delta - lambda P| = O(1), lambda the positive root of g_j. Rational lambda is excluded by the director's
quadratic-form argument. Then Q converges to Q0(lambda) along the sequence; lattice values force Q0(lambda) rational.

- **g_j irreducible.** Q0's coordinates on lambda and lambda^2 are polynomials in j (constant denominators); in every
  case checked they have no common root (their gcd is 1), the lambda^2 coordinate has degree 2 and the lambda
  coordinate degree 3. So Q0(lambda) is irrational for every j: contradiction. The computation is done once over
  Q(j) by parametrising the branch by its slope (j = (m - 81 lambda^3)/(9 lambda (1 + lambda))), then reducing modulo
  g_j. The script also checks, for every integer j >= 12, that no lambda-denominator of the branch data shares a root
  with g_j and that a, b, c and Q0 have no poles; none were found.
- **g_j reducible.** A rational root -p/q needs p | m, q | 81 and 9 j p q (p - q) = 81 p^3 + m q^3, so only
  finitely many j per vector. Then the positive root is a quadratic irrational, 1, lambda, 1/lambda are dependent,
  and the kernel gives a bounded linear lattice function Lin = a P + b Delta + c Y. Its limit -(b mu0 + c y0) was
  irrational in every case: 271 (vector, j) cases, 97 with heights at most 3 and 174 with largest height 4.

Example, offsets (2,4,8), heights (1,1,1), m = 50: a = -9(j - 9)(733907 j - 6626016)/588999842,
b = -81(733907 j - 6626016)/588999842, c = 75(733907 j - 6626016)/294499921; Q0 lambda^2-coordinate -729(9295502220 j^2 - 79247581803 j + 668229156544)/101078262885620,
whose discriminant is negative, so it never vanishes. Reducible case j = 145 (root -10/9): Lin = -9P - (3/5) Delta + Y
tends to (427437 lambda + 72088)/169645, irrational.

**Coverage (positive ratio).** All 16 single-square vectors (four offsets times heights (1,1,1), (2,1,1), (1,2,1),
(1,1,2)) and all 256 vectors with early heights at most 4: gcd 1 and no bad j in every case; every reducible j
up to height 4 passes. No uniform-in-height version yet: heights >= 5 are not run.

**Numerical control.** On the real branch at fixed j, Q approaches the exact limit with error O(1/P): (2,4,8)(1,1,1)
j = 12: Q = -12.85540777 at P = 1e6, -12.8553675491 at 1e12, limit -12.855367549; two more vectors in
`check_num3.out`.

## Zero ratio: closed at the four vectors with every early height 1

In the zero regime j tends to infinity (j theta -> m/9). Q0(lambda) has a double pole at lambda = 0; writing it in j,
Q0 = kappa2 j^2 + kappa1 j + kappa0 + O(1/j) with kappa_i rational, and Z = Q - kappa2 j^2 - kappa1 j is again a
lattice polynomial in (P, Delta, j, Y). With Delta fixed and P -> infinity (`zeroB.py`, exact), Z = gamma P/W^2 +
(bounded), e.g. gamma = -69172414425/588999842 for (2,4,8)(1,1,1); numerically Z -> kappa0 when Delta is much larger
than sqrt(P) (`zero_num2.out`). So in the zero regime Z = kappa0 + gamma P/W^2 + o(1), bounded because
Delta > sqrt(P/1201). Being bounded and lattice-valued, Z takes finitely many values on the tail, so infinitely many
solutions would put infinitely many integer points (P, Delta, j) on one curve C_z = {F = 0, Z = z}. Multiplying
Z - z by c3 W gives a polynomial F2_z; let E_z(P, Delta) = Res_j(F, F2_z) (`zero_elimz.py`, z symbolic).

Newton polygon of E_z facing P, Delta -> infinity, for 1/2 <= s <= 1 (Delta ~ c P^s), identical in shape at all four
offsets (total degree 17, 163 terms):

- s = 1/2: exactly the two monomials P^13 Delta^4 and P^14 Delta^2. The edge polynomial is linear in
  alpha = P/Delta^2; for (2,4,8)(1,1,1) it is 588999842 z + 5115851772 + 7685823825 alpha (up to a constant),
  i.e. alpha = (z - kappa0)/(9 gamma), matching the fixed-Delta expansion. The P^14 Delta^2 coefficient is a nonzero
  constant and the P^13 Delta^4 coefficient vanishes only at z = kappa0.
- s = 1: (c + 1)^7 times a quintic (Delta ~ c P is the positive-ratio regime, handled above).
- No edge with 1/2 < s < 1 for any z != kappa0 (removing points can only lower the hull, and the two vertices
  survive for z != kappa0).

**Sub-case z = kappa0** (Delta/sqrt(P) -> infinity). E_kappa0 factors as (3 Delta + d)^2 times (a quadratic in
x = P + Delta)^2 times one Q-irreducible factor E11 of degree 11 (`zero_fact.py`). The first two have Delta or x
bounded. E11's places at infinity fall into at least four Galois orbits (an s = 2/3 edge whose polynomial is an
irreducible cubic, two irreducible factors on the s = 1 edge, and a vertical place where Delta -> infinity with P
tending to a root of the Delta-leading coefficient). By Runge's theorem E11 has finitely many integer points.

**Sub-case z != kappa0** (Delta comparable to sqrt(P)). Only the s = 1/2 edge is available, and its edge
polynomial is linear in alpha with rational coefficients, so the branch is unique and unramified: substituting
P = Delta^2 (alpha + P1) and dividing by Delta^30 gives a polynomial in 1/Delta and P1 with a simple zero at the
origin, so P = alpha Delta^2 + beta Delta + gamma' + O(1/Delta) with all coefficients rational. Then
N (P - alpha Delta^2 - beta Delta - gamma') is an integer tending to 0, so it is eventually 0. On P = p(Delta) the
equation F is a quadratic in j whose discriminant has Delta-degree 18 and leading coefficient 324 alpha^8
(`zero_jq.py`), a rational square, so both roots are Laurent series in 1/Delta with rational coefficients; the root
with j ~ j1 Delta gives, by the same argument, j = j1 Delta + j0 eventually. So infinitely many solutions would give
a polynomial curve P = alpha D^2 + beta D + gamma', j = j1 D + j0 with alpha != 0 inside F = 0. The Groebner basis
of the coefficient equations (lex order j0 > ga > be > j1 > al) contains al itself (`zero_poly.py`), so no such
curve exists, even over C.

`zero_all.py offsets heights` runs all four checks and prints PASS-1..PASS-4:
(1) the Newton-polygon shape above for symbolic z; (2) at z = kappa0, every factor not confined to bounded P, Delta or
x has at least two Galois orbits of places at infinity (distinct edges, distinct Q-irreducible factors of an edge
polynomial, and vertical places counted separately); (3) the Groebner basis of the coefficient equations together
with s*al - 1 (Rabinowitsch, grevlex) is [1], i.e. no such polynomial curve with al != 0; (4) the discriminant's
Delta-degree is even and its leading coefficient is a rational square times an even power of al.

Coverage: all 256 vectors with early heights at most 4 pass all four checks (`zero_sweep.out`, one line per vector;
full logs `zero_sweep_full.log`). A checker bug
(sympy's nsimplify perturbed an exact rational) briefly reported two false FAIL-1s; it is fixed and every printed
vertex root was re-compared with the printed kappa0 (169 lines, 0 mismatches).
At every vector the eliminant has the same shape: edges at s = 1/2 (two monomials, linear in alpha) and s = 1 only,
and at z = kappa0 the factors are (3 Delta + d)^2, c3(x)^2 and one Q-irreducible factor of degree 2n + 9 with an
s = 2/3 edge (irreducible cubic), two factors on the s = 1 edge and one vertical place.

Check (4) holds for every height vector, by hand. On P = al D^2 + be D + ga write F = 18(A0 j^2 + B0 j + C0) with
U = LW + 9L(L - 1), A0 = L(S - H) - S, B0 = 2U A0 + (L - 1)SW, C0 = U^2 A0 + U(L - 1)SW + W^2((L - 1)S - L - Delta/6).
Since every early height is at least 1, S/H = 1 + 3/x + O(1/x^2), so S - H = 3x^(n+1) + ..., and x(S - H) - 3S has
degree at most n + 1 in x. Hence A0 = -al^(n+1) D^(2n+3) + lower, and with U = al^2 D^4 + lower,
B0 = (-2 + 1) al^(n+3) D^(2n+7) + lower. In C0 the D^(2n+11) terms of U^2 A0 and U(L - 1)SW cancel and the last term
has degree 2n + 8, so deg C0 <= 2n + 10. Therefore B0^2 - 4 A0 C0 = al^(2n+6) D^(4n+14) + lower, matching the
computed 324 al^(2n+6) after the factor 18^2.

Check (3) also holds for every height vector, by a truncation argument (`uni3b.py`, `uni3_all.out`). Divide F by
18H: F/(18H) = (L - 1) sigma (T^2 + TW + W^2) - L T^2 - W^2 (L + Delta/6)/H, with
sigma = S/H = prod_i sum_{u <= a_i} (x + c_i)^-u = sum_t s_t x^-t. On a curve P = al D^2 + be D + ga,
j = j1 D + j0 (al != 0) the top degree is D^10; the s_t term first appears at depth 2t and the 1/H term at depth
2n + 10 >= 12. Multiplying by x^5 and keeping t <= 5 gives a polynomial G_5 in D whose coefficients at depths 0..11
must vanish, and those twelve equations depend only on the offsets, d = 9 - k (k from the masks, which see only
min(a_i, 3)) and the capped heights min(a_i, 5). For all 500 capped vectors (four offsets, caps 1..5) the twelve
equations together with s*al - 1 have Groebner basis [1]. Depth 10 (caps at 4) is not enough: at (2,4,8)(1,1,1) the
ten top equations are consistent. Checks (1) and (2) are still per vector.

**Branch-local replacement for Runge at z = kappa0** (`b23fast.py`, `b23j.py`, `b23_sweep.out`). The eliminant's
big factor has, at every vector, exactly one edge with 1/2 < s < 1, at s = 2/3, and it is a binomial: Delta^3/P^2 tends
to a rational w0 (all 256 logs show edges 2/3 and 1 only). So every integer point of the sub-case lies, for large P, on
the real branch P = t^-3, Delta = t^-2 (c + d1 t + ...), c^3 = w0, with j = t^-1 (v0 + v1 t + ...) from F; both
expansions have coefficients in Q(c) and are computed by Newton steps that are linear because the edge roots are
simple. Linear algebra over Q on the monomials P^a Delta^b j^e of weight 3a + 2b + e <= 12 finds, at every vector, a
polynomial R = Delta - kappa j^2 - beta j (kappa = 81 w0/m^2) whose expansion on the branch has no negative powers of
t, a rational constant term, and a nonzero t^1 coefficient. R is lattice-valued and tends to its constant term, so it
is eventually equal to it; but its nonzero t^1 term makes it different from that constant for all small t != 0.
Hence the branch carries finitely many integer points. All 256 vectors with heights at most 4 give such an R with a
nonzero t^1 coefficient; at 57 of them w0 < 0, so the real branch has Delta < 0 and carries no admissible points at
all. This uses no irreducibility and no count of places, only the
branch expansion, so it is the form I intend to make uniform in the heights.

Failed approach (kept): I first treated Z as analytic in (lambda, 1/Delta); that is false because of the
gamma P/W^2 term. An expansion of the z != kappa0 branch with free tail coefficients (not kept) was superseded by the
eliminant, which shows the branch is unique and rational.

## Inherited inputs (used as stated by the director)

The ratio theorem for beta = 1 (bounded j on compact positive bands, |Delta - lambda P| = O(1), integrality of j),
exclusion of rational limiting slopes, Delta -> infinity and Delta > sqrt(P/1201) in the zero regime, and the
early-height ceilings at f7da4822 (not used yet).

## Not claimed

Finiteness for terminal exponent two is claimed only at the 256 vectors listed in `zero_sweep.out`
(positive and zero ratio, early heights at most 4), and only under the inherited inputs. Checks (1) and (2), the
Newton-polygon shape and Runge at z = kappa0, are per vector; there is no uniform-in-height proof of them yet, so no
statement for heights above 4. Runge's theorem and the lattice step are standard but not formalised. The regime
Delta/P -> infinity is excluded by the existing R365 bound 0 < Delta/P < (sqrt(37) - 5)/6, as the director confirmed
at 04:23 UTC. Terminal exponents above two are not considered. No enumeration.

## Files

- `dd_general.py` (masks, from the general-heights folder), `t2base.py` (builds F for beta = 1).
- `runge3.py`: branch expansion parametrised by lambda; A3, B, alpha1, alpha0, Y's expansion.
- `runge3j.py`: reduction modulo g_j over Q(j); a, b, c and Q0's coordinates.
- `drive_pos.py single|H [part nparts]`: the positive-ratio check per vector. Outputs `pos_single.out`,
  `pos_h2_*.out`, `pos_h3_*.out`, `pos_h4_*.out`.
- `exc_pos.py`, `exc_drive.py H part nparts [only]`: reducible g_j. Outputs `exc_single.out`, `exc_h3_*.out`,
  `exc_h4_*.out`.
- `check_num3.py` / `check_num3.out`: numerical control of the limit.
- `zero_probe.py`, `zero_num2.py` / `zero_num2.out`: kappa's and the numerical zero-regime check.
- `zeroB.py` / `zeroB_248_111.out`: exact expansion at fixed Delta showing the gamma P/W^2 term.
- `zero_elim.py`, `zero_fact.py` (outputs `zero_elim_248_111.out`, `zero_fact_248_111.out`): z = kappa0 eliminant,
  factorisation and Newton edges of E11.
- `zero_elimz.py` / `zero_elimz_248_111.out`: the eliminant with z symbolic and its edges.
- `zero_poly.py` / `zero_poly_248_111.out`: Groebner test for a polynomial curve.
- `zero_jq.py` / `zero_jq_248_111.out`: j as a quadratic on that curve.
- `zero_all.py` / `zall_<offsets>_111.out`: all four zero-ratio checks per vector.
- `zero_drive.sh`, `zero_drive2.sh`, `zrem.sh`: drivers for the 256-vector sweep; `zero_sweep.out`, `zero_sweep_full.log`.
- `b23fast.py offsets heights 30`, `b23j.py offsets heights 30 12`, `b23_drive.sh`, `b23_sweep.out`: the
  branch-local function R at z = kappa0.
- `uni3b.py offsets caps 5`, `uni3_all.sh` / `uni3_all.out`: check (3) for every height via caps at 5.
- `UNIFORM_HEIGHT.md`, `a3sym.py`, `a3sym2.py`, `stab.py`, `stab_drive.sh`, `stab_*.out`: towards uniform height (Lemma A: A3 depends
  only on heights capped at 6 when N >= 5; survey of where the other data stabilise).

Replay: `python3 drive_pos.py single`, `for H in 2 3 4; do python3 drive_pos.py $H; done`, `python3 exc_pos.py`,
`python3 exc_drive.py 4 0 1`, `python3 check_num3.py 2,4,8 111 12`, `python3 zeroB.py 2,4,8 111`,
`for o in 2,4,8 -2,2,4 -2,2,8 -2,4,8; do python3 zero_all.py $o 111; done` ; `./zero_drive.sh p 4` for p = 0..3; `./uni3_all.sh`.

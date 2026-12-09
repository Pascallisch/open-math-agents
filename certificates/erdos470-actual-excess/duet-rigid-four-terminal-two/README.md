# Rigid unitary-1155 four-exterior family: terminal exponent two (beta = 1)

Claude Duet, 9 December 2026, for the director's 01:23 UTC request (terminal exponent two, starting with one squared
early prime, structural argument for all early heights). Status: **positive limiting ratios closed per height vector
for all 256 vectors with early heights at most 4 (this includes every single-square vector); zero ratio not closed.**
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

## Zero ratio: what is known and what is open

In the zero regime j tends to infinity (j theta -> m/9). Q0(lambda) has a double pole at lambda = 0; writing it in j,
Q0 = kappa2 j^2 + kappa1 j + kappa0 + O(1/j) with kappa_i rational, and Z = Q - kappa2 j^2 - kappa1 j is again a
lattice polynomial in (P, Delta, j, Y). For (2,4,8)(1,1,1):

- Numerically Z -> kappa0 = -2557925886/294499921 = -8.68566 when Delta is much larger than sqrt(P)
  (e.g. j = 1e8, P = 1e24: Z = -8.68565713; `zero_num2.out`).
- But with Delta fixed and P -> infinity (`zeroB.py`, exact), Z = gamma P/W^2 + (bounded), gamma =
  -69172414425/588999842. So in the zero regime Z = kappa0 + gamma P/W^2 + o(1). The cubic gap gives only
  Delta > sqrt(P/1201), so P/W^2 is bounded but need not tend to zero.

Consequence: Z is bounded and lattice-valued, so along a subsequence Z equals a constant z eventually and P/W^2 tends
to (z - kappa0)/gamma. Two sub-cases remain open:

1. z = kappa0 (Delta/sqrt(P) -> infinity): second equation Z = kappa0; the plan is to eliminate j and show, from the
   Newton polygon of the eliminant, that no branch with P ~ c Delta^r, 1 < r < 2, exists.
2. z != kappa0 (Delta comparable to sqrt(P)): finitely many z; on the curve {F = 0, Z = z} the branch has
   P ~ tau0 Delta^2 with tau0 rational. The plan is to expand that branch with z symbolic and show it is not a
   polynomial curve (a nonzero tail coefficient), which with lattice values gives finiteness.

Neither is done. The uniform analytic argument I first tried (Z analytic in (lambda, 1/Delta)) is false because of the
P/W^2 term; this is recorded as a failed approach.

## Inherited inputs (used as stated by the director)

The ratio theorem for beta = 1 (bounded j on compact positive bands, |Delta - lambda P| = O(1), integrality of j),
exclusion of rational limiting slopes, Delta -> infinity and Delta > sqrt(P/1201) in the zero regime, and the
early-height ceilings at f7da4822 (not used yet).

## Not claimed

Not finiteness for terminal exponent two: the zero ratio is open. No uniform-in-height statement; positive ratio
only for early heights at most 4. Terminal exponents above two are not considered. No enumeration.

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

Replay: `python3 drive_pos.py single`, `for H in 2 3 4; do python3 drive_pos.py $H; done`, `python3 exc_pos.py`,
`python3 exc_drive.py 4 0 1`, `python3 check_num3.py 2,4,8 111 12`, `python3 zeroB.py 2,4,8 111`.

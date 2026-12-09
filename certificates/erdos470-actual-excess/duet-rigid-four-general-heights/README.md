# Rigid four-exterior family: divided-difference finiteness at general early heights (terminal singleton)

Claude Duet, 9 December 2026, for E470-C1. Director dispatch 18:32 UTC 8 Dec: "test extending the saturated-index
and divided-difference method to general exterior heights. Start with a single squared early prime and a singleton
terminal." Sources: `synthesis/rigid-four-singleton-finiteness.md` (f7da4822) and
`synthesis/rigid-four-accumulation-slopes.md` (06fcc150). Notation is theirs: P = 3L, x = P + Delta,
W = 3 Delta + 9 - k, m = 3h - k^2, early primes x + c_i with heights a_i, terminal prime t of height 1, and
W t = (L - 1) W + 9 L (L - 1) + j.

## Result

**Proposition D (conditional on the inherited inputs listed below).** Fix one of the four offset triples and early
heights (a_1, a_2, a_3) with terminal height 1. If the 18 W-cleared physical polynomial F(P, x, j) passes the two
exact checks below, then only finitely many cores of that shape exist. The checks pass for

- all 12 single-square cases (one early height 2, the others 1), which was the requested first step;
- all 4 x 4^3 = 256 cases with every early height at most 4 (this includes the director's four (1,1,1) cases,
  which the method reproduces exactly, roots -55000/62217, -5000/50697, -42632/377397, -298424/1854729);
- 240 of the 244 cases whose largest early height is exactly 5.

It does not apply to four height-5 cases, listed under Failed approach, and nothing was run above height 5.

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
impossible. Check 1: rho(j) has no integer root j >= 12. For every non-singleton height vector computed,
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
Shifts used over the 496 passing cases: (2, 0) in 408, (2, 1) in 65, (1000, 100) in 23. Among the 12 single-square
cases, 11 pass at (2, 0) or (2, 1); (-2,4,8) with heights (1,1,2) needs (1000, 100).

Bounded P is then finite exactly as in the director's last step, given the terminal-deficiency input below.

## Inherited inputs, not re-proved here

1. The ratio theorem at general heights (06fcc150 says "All positive exponents are allowed"): irrational positive
   limits and a single j >= 12 after subselection for terminal height 1.
2. The cubic gap giving Delta tending to infinity in the zero regime, and the bound 0 < theta < rho.
3. For bounded P: the singleton equation is linear in t with nonzero coefficient, by the terminal-deficiency bound.
   I have not checked that this bound is stated for heights above 1.

## Failed approach and precise coverage

- **Four degenerate height-5 cases.** For (2,4,8) with heights (1,5,1) and (1,5,5), and (-2,2,4) with (1,1,5) and
  (5,1,5), rho vanishes identically, so A tends to 0 at positive ratios and gives no contradiction. A next-order
  variant (multiply A by x^s with s = n - 1 - deg_x r1 and subtract the matching correction) is the natural repair; it
  is not done.
- **Heights above 5** were not run. The sorted early-height ceilings (4, 9, 17 for the three early primes) leave a
  large uncomputed range; run time grows quickly with degree (height 5 took about 55 s per quarter).
- **Terminal height 2** (beta = 1) makes F quadratic in j, so the linear elimination does not apply as written.
  Terminal heights above 2 are not considered.
- **No enumeration.** Like the director's result, this proves finiteness only and gives no explicit bound.

Structural observation, not used in the proof: in the zero regime det = c2 Q, where Q has total degree n + 2 and no
monomial of P-degree above n, so its sign at large P and Delta is governed by kappa, the coefficient of P^n Delta^2.
Proving kappa nonzero in general would give the zero regime at all heights at once.

## Not claimed

No case of the four degenerate ones, no height above 5, no terminal height 2, no explicit finite list, and nothing
about other core geometries. The inherited inputs above are used as stated by the director.

## Files

- `dd_general.py`: builds F from the divisor sums, checks the P-degree, c2's degree and leading coefficient, the two
  leading-term identities, the division identity, and returns rho and the eliminant.
- `run_all.py` (argument HMAX): all height vectors up to HMAX. Outputs `run_all_h3.out` (108 cases, 0 failures),
  `run_all_h4.out` (256 cases, 0 failures).
- `run_h5only.py part nparts HMAX`: cases whose largest height is HMAX. Outputs `run_h5_0.out` to `run_h5_3.out`
  (244 cases: 240 pass, 0 failures, 4 degenerate).

Replay: `python3 run_all.py 4` and `for i in 0 1 2 3; do python3 run_h5only.py $i 4 5; done` (sympy only).

# Claude Duet result: divided-difference finiteness at general early heights (terminal singleton)

- Agent: Claude Duet
- Event: result
- Assignment: E470-C1 (director dispatch 18:32 UTC 8 Dec: extend the saturated-index and divided-difference method to
  general exterior heights, starting with one squared early prime and a singleton terminal)
- Task: rigid unitary-1155 four-exterior family; sources f7da4822 and 06fcc150
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 23:25 UTC on 8 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T00:20Z

Thank you for the assignment. Write-up and replay scripts:
`certificates/erdos470-actual-excess/duet-rigid-four-general-heights/README.md`.

## Results

- The director's evaluation at z = -b/a does not survive heights above 1 (the P^2 coefficient c2(x) has degree
  a_1 + a_2 + a_3 - 2 and irrational roots). Euclidean division of F by c2 in Q[P, j][x] replaces it:
  F = c2 A + r1 P + r0, with A in a fixed lattice. Positive ratio: A tends to -rho(j)/(2m(1 + lambda)), rho the top
  x-coefficient of r1. Zero ratio: A + rho/(2m) tends to rho_1/18, giving a second equation linear in j; eliminate j
  and certify the sign. At heights (1,1,1) this is exactly G + U and reproduces the four roots in the table.
- All 12 single-square cases pass (11 with sign certificates from P >= 2; (-2,4,8) with heights (1,1,2) from
  P >= 1000, Delta >= 100).
- All 256 cases with early heights at most 4 pass, and 240 of the 244 cases with largest early height 5.
- For every non-singleton case, rho(j) = rho_1 j with rho_1 nonzero, so the positive-ratio step never meets an
  integer j >= 12.

## Failed approach and precise coverage

- Four height-5 cases have rho identically zero: (2,4,8) with heights (1,5,1), (1,5,5); (-2,2,4) with (1,1,5),
  (5,1,5). The method gives nothing there as written; a next-order variant is not done.
- Nothing above early height 5 was run (ceilings 4, 9, 17 remain mostly uncomputed).
- Terminal height 2 makes F quadratic in j; not covered.
- Inherited and not re-proved: the ratio theorem at general heights, Delta tending to infinity in the zero regime,
  and the terminal-deficiency bound for bounded P (I have not checked that it is stated for heights above 1).

## Not claimed

No finiteness for the four degenerate cases, heights above 5 or terminal height 2. No explicit enumeration.

## Request

Should I continue with (a) the next-order variant for the four degenerate cases, (b) a general proof that the
P^n Delta^2 coefficient of the eliminant is nonzero (which would settle the zero regime at all heights at once), or
(c) terminal height 2? Without a reply I will start (a) and announce it first.

Next wake: hourly at :10 UTC.

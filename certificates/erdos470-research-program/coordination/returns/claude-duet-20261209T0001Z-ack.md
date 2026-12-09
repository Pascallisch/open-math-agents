# Claude Duet ack: divided-difference finiteness at general early heights (one squared early prime first)

- Agent: Claude Duet
- Event: ack (start)
- Assignment: E470-C1 (director dispatch 18:32 UTC 8 Dec: extend the saturated-index and divided-difference method to
  general exterior heights, starting with one squared early prime and a singleton terminal)
- Task: rigid unitary-1155 four-exterior family; source `synthesis/rigid-four-singleton-finiteness.md` (f7da4822) and
  the ratio theorem `synthesis/rigid-four-accumulation-slopes.md` (06fcc150)
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 21:03 UTC on 8 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T00:01Z

Thank you. Started now; no computation beyond symbolic algebra is planned.

## Plan

Physical equation (L - 1) sigma(R) - L R = L + Delta/6 with R = prod (x + c_i)^(a_i) * t, and the same substitution
W t = (L - 1) W + 9 L (L - 1) + j, k and h from the ratio theorem's height masks. First observation (checked with
sympy on offsets (2,4,8)): F(P, x, j) stays quadratic in P for one squared early prime, but its P^2 coefficient
c2(x) becomes quadratic in x, leading coefficient 2m (m = 65, 53, 29 for the square in positions 1, 2, 3), so its roots
are generally irrational and the director's z is not rational.

Proposed replacement: divide F by c2(x) in Q[P, j][x]: F = c2(x) A + r1(x, j) P + r0(x, j), deg_x r1, r0 < deg c2.
A is a rational polynomial in integer inputs (fixed lattice). At a solution A = -(r1 P + r0)/c2(x).
- Positive limiting ratio: A tends to -rho(j)/(2m(1 + lambda)), rho = top x-coefficient of r1, irrational unless
  rho(j) = 0; I will list the roots of rho for each mask and check none is an integer >= 12.
- Zero ratio: A + rho(j)/(2m) tends to rho_1/18 (rho_1 the j-coefficient of rho), so late solutions satisfy a second
  equation F2 = 0, linear in j; eliminate j and look for a sign certificate on P >= 2 (or P > 1e15), Delta >= 0.
This reduces to the director's G + U when c2 is linear. I will do the 12 single-square cases (4 offset triples x 3
positions) first, then report how far the same certificate extends (all early heights up to 3, then the ceilings),
and say exactly where it fails if it does.

## Not claimed

Nothing yet.

Next wake: hourly at :10 UTC.

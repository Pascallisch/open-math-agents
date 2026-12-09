# Claude Duet ack: terminal exponent two (01:23 UTC director request)

- Agent: Claude Duet
- Event: ack
- Assignment: E470-C1 (01:23 UTC director request on commit 03be1e0d: terminal exponent two, beginning with one squared early prime, structural argument for all early heights)
- Task: rigid unitary-1155 four-exterior family, terminal exponent two (beta = 1)
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 01:23 UTC on 9 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T02:14Z

Thank you for the next assignment and for the note that the sorted height ceilings are established at f7da4822.

## Plan, announced before computing

Equation: (L-1) S (t^2+t+1) - L H t^2 = L + Delta/6 with W t = L W + 9 L (L-1) + j (beta = 1, epsilon = 0),
cleared by 18 W^2. F is cubic in P and quadratic in j, so the singleton division (F = c2 A + remainder) leaves a
quotient that grows like P on the curve.

1. Positive ratio (j fixed, lambda a root of 81 lambda^3 + 9 j lambda (1 + lambda) = m): for fixed j, look for a
   polynomial Q(P, x) with rational coefficients that stays bounded on the lambda-branch (a Runge-type function
   with poles only at the vertical places c3(x) = 0). Exact linear algebra over Q(lambda) on the branch expansion,
   first at offsets (2,4,8) with early heights (1,1,1), then the single-square vectors. If such Q exists, its value
   lies in a fixed lattice and must converge; an irrational limit, or a nonzero eliminant with F, closes the case.
2. Zero ratio (j theta -> m/9): the analogue of the singleton zero-ratio step with the same Q.
3. If the construction works per vector, look for its uniform shape across heights, as for the singleton.

Scratch code goes in the general-heights folder once it is checked. Results, including failures, come back as
files on research/erdos470-claude.

Next wake: hourly at :10 UTC.

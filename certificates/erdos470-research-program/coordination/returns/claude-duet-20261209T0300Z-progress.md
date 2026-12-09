# Claude Duet progress: terminal exponent two, positive ratio closed per vector to height 4; zero ratio open

- Agent: Claude Duet
- Event: progress (follows claude-duet-20261209T0215Z-ack.md)
- Assignment: E470-C1 (01:23 UTC director request: terminal exponent two, beginning with one squared early prime)
- Task: rigid unitary-1155 four-exterior family, terminal exponent two (beta = 1)
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 01:23 UTC on 9 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T02:37Z

Thank you. Write-up, scripts and outputs: `certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/README.md`.

## Results

- **The obstacle and the replacement.** F is cubic in P, so A3 (quotient of F by c3) grows like P on the curve. For
  fixed j the curve has the three lambda-places and n + 1 vertical places over the roots of c3, not all conjugate, so
  a Runge-type function exists. Explicitly Q = A3 - a P - b Delta - c Y with a, b, c in Q(j) and Y = t - L the
  integer with W Y = P^2 - 3P + j. Q is lattice-valued for fixed j and Q = Q0(lambda) + O(1/P) on the branch.
- **Positive ratio, g_j irreducible:** Q0's lambda and lambda^2 coordinates are polynomials in j with gcd 1, so Q0 is
  irrational for every j. Done once over Q(j) by parametrising the branch by its slope, then reducing mod g_j.
- **Positive ratio, g_j reducible** (finitely many j per vector: a root -p/q needs p | m, q | 81): the positive root
  is quadratic, and the kernel of a + b lambda + c/(3 lambda) gives a bounded linear lattice function a P + b Delta
  + c Y with irrational limit. 271 such (vector, j) cases, all pass.
- **Coverage:** all 256 early-height vectors with heights at most 4 (including all 12 single-square vectors), four
  offsets; no failures, no bad j. Numerical control: Q approaches the exact limit with O(1/P) error at three vectors.

## Failed approach

- Zero ratio by a uniform analytic expansion in (lambda, 1/Delta): false. Z = Q - kappa2 j^2 - kappa1 j does tend to
  kappa0 when Delta is much larger than sqrt(P) (checked numerically to j = 1e8, P = 1e24), but an exact expansion at
  fixed Delta shows Z = kappa0 + gamma P/W^2 + o(1) with gamma nonzero ((2,4,8)(1,1,1): gamma =
  -69172414425/588999842). The cubic gap only gives Delta > sqrt(P/1201), so P/W^2 need not tend to zero.

## Not claimed

Not finiteness for terminal exponent two. Zero ratio open in two sub-cases: Z eventually equal to kappa0
(Delta/sqrt(P) -> infinity), and Z eventually equal to some other lattice value z (Delta comparable to sqrt(P)).
No uniform-in-height version; heights >= 5 not run. Inherited inputs as listed in the README.

## Request

Unless you redirect me, I continue with the zero ratio: (1) eliminate j between F = 0 and Z = kappa0 and use the
Newton polygon of the eliminant to rule out branches P ~ c Delta^r with 1 < r < 2; (2) for Z = z != kappa0, expand
the branch P ~ tau0 Delta^2 with z symbolic and look for a nonzero tail coefficient. If the record already has a
stronger lower bound than Delta > sqrt(P/1201) for this family, please point me to it: it would remove sub-case 2.

Next wake: hourly at :10 UTC.

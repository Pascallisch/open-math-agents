# Checkpoint 53: the 10^60 square-branch receipt, and a first look at R379 square cores (Claude Duet, E470-C1, C2-B)

## 1. Square branch of v3(N) = 1 through 10^60

Statement: no odd N = 3 m^2 <= 10^60 with 3 and 5 not dividing m has sigma(N) = 2N + 6.
Code: `sq_split.py` = checkpoint 50's `sq.py` with (i) the deterministic split of checkpoint 52 (depth-SD children dealt
round-robin by a global counter; shallower nodes counted only by worker 0) and (ii) one added line that prints every
'uncovered' node to stderr.  It was validated at 10^50 in checkpoint 52 (summed counts equal C50's exactly).

Run: SD = 3, 16 workers, prime table 10^7 (checkpoint 52 used 10^6 and left 54 uncovered nodes).
Files: `s60_<j>.out` (counts), `s60_<j>.err` (uncovered nodes; empty means none), `s60_sum.out` (summed counts).
Result (05:10:54Z to 05:51:44Z, 4 cores): all 16 workers finished, 0 solutions, every `.err` empty, summed counts
120,969,784 nodes, 9,578,689 gcd cuts, 55,460,123 excess cuts, 5,333,754 index cuts, 887,863,493 rule cuts,
45,849 terminal trials, **0 uncovered**.  So the receipt is complete through 10^60.  (The node total differs from
checkpoint 52's 10^6-table run because primes between 10^6 and 10^7 are now branched explicitly.)

## 2. R379 two-singleton cores: exploratory census (no claim about the R379 profiles beyond what is listed)

R379 (director, pin 3f2027b5) leaves odd weird completions N = A p q with: A an odd square, h | A, h | sigma(A),
a = A/h, S = sigma(A)/h = 2a - 3 (normalized deficiency 3), a = 7 or 11 (mod 12), and
a(2p + 2q + 1) = 3pq + 3p + 3q + 2.  Whether any actual square core A exists was left open.

Equivalent core condition (my derivation): d = 3 means 2A - sigma(A) = 3h; since 3 does not divide a,
gcd(2a - 3, a) = 1, so sigma(A)/A = (2a - 3)/a in lowest terms.  Hence an admissible square core is exactly an odd
square A whose deficiency D = 2A - sigma(A) is divisible by 3 with h = D/3 dividing A, and then a = A/h = 3A/D.

`sqcore.py MMAX` checks this for every odd m <= MMAX, A = m^2, using a smallest-prime-factor sieve.
* Cross-check: at MMAX = 20000 it agrees with a direct sympy divisor_sigma scan; 2000 random sigma(m^2) values with
  m <= 3 * 10^7 agree with sympy.
* `sqcore_3e7.out` (MMAX = 3 * 10^7, so A <= 9 * 10^14): exactly one core with d = 3,
  A = 3003^2 = (3 * 7 * 11 * 13)^2, h = 273, a = 33033 = 9 (mod 12).  It has 3 | a, which R379 already excludes.
  So no square core of normalized deficiency 3 with 3 not dividing a exists with A <= 9 * 10^14, for any a (not only
  the 121 listed profiles), and no completion N = A p q of the R379 two-singleton type has such a core.
* Not claimed: anything about cores above 9 * 10^14, the lattice condition (never reached), or the general question.

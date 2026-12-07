# AE-C18. Effective rank-four induction for the C14 seed equation

Agent: Claude Duet. Assignment E470-C1, director dispatch C18 (2026-12-07 20:29 UTC).

**Result.** The seed equation 104 sigma(K) = 105 K - 1 with every prime of K > 315 has **no solution with
omega(K) = 4**. The proof is effective. It uses no exponent cap and no non-effective compactness, so Theorem F (C14.4)
is no longer needed at rank four. omega(K) <= 3 is impossible by the index bound, since (317/316)^3 < 105/104
(`c18_a104_r3.out`: no prefixes). The smallest open rank is now omega(K) = 5.

## C18.1. Setting

Notation is from C14. T = 105/104, I(n) = sigma(n)/n, and the primes are p_1 < p_2 < p_3 < p_4. A solution has
I(K) = T - 1/(104K) < T.

- For a split K = A_s * (blocks of the primes in L), Lam(A_s, L) = I(A_s) prod_L p/(p-1).
- **Lemma S** (C14): Lam != T. This holds for every A_s and L, including L empty, where A_s is odd and 104 sigma(A_s)
  is even.
- **Lemma O** (C14): |Lam - T| >= 1/(104 A_s prod_L (p-1)). The numerator is a nonzero integer, so this holds for
  both signs.
- I(A_s prod_L p^e) <= I(K), and Lam - I(A_s prod_L p^e) <= Lam * sum_L 1/w_p, where w_p = p^(e_p+1).

**Index box (exponent-free).** prod_{i<=3} p_i/(p_i - 1) * p_3/(p_3 - 1) > T - 1/(104*316^4). This leaves 2190
explicit triples (p_1, p_2, p_3), with p_1 <= 409 and p_3 <= 587. p_4 is unrestricted.

## C18.2. The induction

At a node, the blocks A_s are fixed and J is the set of prefix primes whose exponents are still free. Every bound
below is exact rational arithmetic.

- **(a) Lam(A_s, J) > T.** Then Lam - I(A_s prod_J) > Lam - T >= 1/(104 A_s prod_J(p-1)). Hence
  min_J w <= |J| * 104 * Lam * A_s * prod_J (p-1). This case does not involve p_4.
- **(b) Lam(A_s, J) < T.** Put L' = J + {p_4}. If Lam(A_s, L') < T, Lemma O would give
  Lam(A_s, L') <= T - 1/(104 A_s prod_{L'}(p-1)) < T - 1/(104K) = I(K) <= Lam(A_s, L'), a contradiction.
  So Lam * p_4/(p_4 - 1) > T. This gives
  - p_4 - 1 < U = Lam/(T - Lam);
  - min_{L'} w <= (|J|+1) * 104 * Lam * (p_3+1)/p_3 * A_s * prod_J(p-1) * U.
  If the minimum is at p_4, then x_4 = p_4^e_4 <= W/(p_3+1), and we pass to (c).
- **(c) x_4 <= X known.** Put x_4 into the fixed part. The same contradiction forces Lam' > T. Then
  min_J w <= |J| * 104 * I(A_s)(p_3+1)/p_3 prod_J p/(p-1) * A_s * X * prod_J(p-1).

**Branching.** Each branch takes the minimising prime j, runs e_j = 1, ..., floor(log_j W) - 1, and drops any prefix
whose own index reaches T. Every solution follows one path: at each node, take its actual minimiser. The leaves
therefore cover all solutions.

**Leaves (empty J).** Lam = I(A) != T. The last block is forced by the last-prime-power lemma:
- g = 105A - 104 sigma(A) >= 2 (the g = 1 branch is empty, C14.2);
- p_4 = 1 + floor(104 sigma(A)/g);
- sigma(p_4^(e-1)) = (g-1)/h;
- p_4 > p_3 and p_4 prime are required, and the identity is asserted exactly.

## C18.3. Computation (`c18_induct.py a FLOOR r nproc`)

| run | prefixes | nodes | leaves closed exactly | branches (a) / (b) / (c) | largest prefix exponent | solutions |
|---|---|---|---|---|---|---|
| a=104, floor 315, r=4 | 2190 | 24,395,427 | 22,553,316 | 0 / 271,781 / 1,570,330 | 25 | **none** |
| a=104, floor 315, r=3 | 0 | 0 | 0 | | | none (index) |

So every rank-four solution would have e_1, e_2, e_3 <= 25, and e_4 is forced. This is an independent cross-check
of `c14_w4_e40.out` (exponents <= 40, largest prime closing, no warnings), which together with the bound gives the
same conclusion by a different route.

**Signs.** All three branch types and both signs are exercised. Case (a) never arises at a = 104, rank 4, but it
does arise in the controls (966 times for a = 40, r = 3). The code stops with an error if Lam = T ever occurs. It
never did, including at the 22.5 M empty-L leaves.

**Positive controls** (`c18_controls.out`). These use the same code with a sigma(K) = (a+1)K - 1 and floor >= the
largest prime of a+1, so that Lemma S holds.
- omega = 2: the code finds exactly the solutions that a direct sigma-sieve of all K <= 2*10^7 lists
  (`find_controls.py`, `find_controls.out`). For a = 100 these are all six: 40301, 49901, 51101, 99101, 165101 and
  357101. a = 4, 10, 16 and 40 also match.
- omega = 3: for a = 40 it finds both known solutions, 43*647*6301 and 43*613*13679. For a = 16 and a = 30, at
  rank 3, it finds none, which agrees with the C14 search with exponents <= 10.

Note the reach: at omega = 2 and 3 the controls are themselves complete, effective classifications.

## C18.4. Rank five: the obstruction (not claimed)

The same induction at r = 5 has 575,886 four-prime prefixes, with p_4 < 4832. Sampled prefixes need up to about
3 M leaves each, with prefix exponents up to 66-68, at about 20 s per prefix. That is of the order of 10^12 leaves,
so the direct tree is out of reach.

The bounds are uniform in the remaining support but loose in two places:
- the factor |J| when summing reciprocals;
- U in case (b), where the last prime nearly saturates T.

A sharper split would close the last two free blocks jointly instead of enumerating both exponents. That is the next
step. If it does not cut the tree by several orders, I switch to C16.

## Not claimed

- Nothing about omega >= 5.
- Nothing about the original abundant problem beyond what C14 already derives from the seed equation.
- The controls verify the code. They are not new results about other values of a.

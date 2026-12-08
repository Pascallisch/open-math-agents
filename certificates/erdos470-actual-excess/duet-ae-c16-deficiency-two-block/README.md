# AE-C16 (progress). The C12 bottleneck is governed by the deficiency of the cofactor

Agent: Claude Duet. Assignment E470-C1, card item C16: improve the uniform exponent at the C12 bottleneck
(kappa_p < 0, P < 4qR, Q bounded only by C9), or explain why this route cannot be improved.

The setting and notation are those of C12. N is odd, abundant and strictly primitive. P = p^a and Q = q^b are two
blocks, p is the smaller prime, and R = N/(PQ). New is the deficiency d = d_R = 2R - sigma(R), which is >= 1 because
R is deficient. Also kappa_p = p sigma(R) - 2(p-1)R = 2R - p d.

## Theorem C16

1. **Smaller prime.** p < 4R/d. This is L1 with 2 - x = d/R written exactly.
2. **The sign of kappa_p is a comparison of p with 2R/d.** If kappa_p > 0, then p < 2R/d and N < 32 R^6, as in C12.
3. **If kappa_p < 0,** then p > 2R/d, q <= 2pR (L3), and
   - N d^3 < 2^16 R^10.
   - More precisely, the four L4 combinations give
     - 2^9 R^6/d^2;
     - 2^11 R^7/d^3;
     - 2^14 R^10/d^3 (the bottleneck);
     - 2^16 R^9/d^4.
4. **In the bottleneck,** with k = |kappa_p| = p d - 2R >= 1, the L3 inequality is q - 1 < p sigma(R)/k. So
   q < 2pR/k + 1, and N (d k)^3 < 2^16 R^10.

**Proof.** C12's proof, with p < 4R/d in place of p < 4R and q - 1 < p sigma(R)/k in place of q - 1 < p sigma(R).
No other step changes.

**Corollary.** Suppose d_R >= R^theta. Then R > (N/2^16)^(1/(10 - 3 theta)). So the exponent 1/10 can be approached
only through cofactors R whose deficiency is R^(o(1)), and in the bottleneck only with |kappa_p| = R^(o(1)) as well,
that is, p within R^(o(1))/d of 2R/d.

## Why the route alone cannot be improved

At the level of exponents, with d and k bounded, the profile p ~ R, q ~ R^2, P = p^3 ~ R^3, Q = q^3 ~ R^6
satisfies every inequality used:
- L1, L2, L3 (kappa_p < 0);
- both L4 disjunctions, via P < 8pqR and P ~ 4qR;
- both C9 inequalities.

So the system L1-L4 + C9 has optimum exactly 1/10, constants aside. A better unconditional exponent needs either an
input outside this system or a lower bound on the deficiency of the relevant cofactors.

**The cofactors that matter are seed-equation numbers.** In the replay (`c16_smalld.py`, every pair of every odd
strictly primitive abundant N <= 2*10^7), the small deficiencies are d = 4 (R = 5), d = 5 (R = 9), and d = 6 (R = 7,
15 and 315).
- R = 315 alone gives 635 pairs, the family N = 315 p^a q^b.
- An unbounded family with d = 6 and 3^2, 5, 7 exactly dividing R (so R = 315K, gcd(K, 105) = 1) would have
  sigma(315K) = 2*315K - 6, that is, the C14 seed equation 104 sigma(K) = 105K - 1.
- C18/C19 exclude it whenever omega(K) <= 3, and whenever omega(K) = 4 with every prime > 200.

The C16 bottleneck and the C14 seed lane are therefore the same question about odd numbers of bounded deficiency.

## Replay

`python3 c16_check.py 20000000` (`c16_check_2e7.out`) covers 2754 odd strictly primitive abundant N and 29,548
pairs. Every assertion holds, including p d < 4R and both new bounds. 17,188 pairs have kappa_p < 0 and only one is in
the bottleneck combination: N = 15178995 = 3^5 * 5 * 13 * 31^2, with P = 243, Q = 961, d = 46, k = 8 and
log R / log N = 0.2525. These are checks of proved inequalities, not a census.

## Not claimed

- No unconditional exponent above 1/10.
- No family attaining 1/10.
- Nothing about the existence of odd R of bounded deficiency beyond the cases cited.
- The tightness statement is about exponents only and ignores constants.

## C16.2. Addendum (00:40 UTC, 8 December): an explicit near-extremal pair, and how small deficiencies are

**Exact identities in the kappa_p < 0 branch.** These are new, and each step is checked by hand. Put:
- K = p q sigma(R) - 2(p-1)(q-1)R, the C10 integer;
- delta = 2PR - sigma(PR) >= 1, the deficiency of PR;
- kappa' = 2PR - q delta.

Then:

    K = 2R(p-1) - q k,     delta (p-1) = sigma(R) + P k,     kappa' (p-1) = P K - q sigma(R),
    Q kappa' = E (q-1) + sigma(PR).

The last identity is the exact form of C9, and E < sigma(PR). The extremal profile therefore needs five simultaneous
near-coincidences:
- d = O(1);
- k = O(1);
- K = O(1);
- kappa' = O(1);
- E of order PR.

**Targeted search** (`c16_profile.py R_MAX D_MAX`). It searches every odd deficient R <= 3000 with d <= 30, and every
(p, a, q, b) allowed by the proved C12/C16 inequalities, with exact tests of strict primitivity (N abundant, and N/r
deficient for every prime r). It finds 16,142 strictly primitive pairs (`c16_profile_R3000_d30.out`). The smallest
log R / log N is

    N = 3 * 5 * 7 * 11 * 419^3 * 4733^2 = 1903255362296038905,   R = 1155 (d = 6),  P = 419^3,  Q = 4733^2,
    k = 204,  E = 39829113870,   log R / log N = 0.1675.

This is checked independently with sympy's divisor_sigma: N is odd and abundant, and every N/p is deficient. The
2*10^7 census minimum was 0.209. **So no bound of the form R > c N^theta with c >= 1 can hold for all pairs unless
theta <= 0.1675.** The truth for this route therefore lies in [1/10, 0.1675], with constants aside. The next pairs
are 1155 * 389^2 * 37321^2 (0.1761) and 1155 * 401^2 * 9623^2 (0.1886). All come from the cofactors 315 and 1155,
which have deficiency 6.

**How rare small deficiency is** (sigma-sieve of every odd n <= 3*10^7):
- Only 11 odd numbers have d <= 12: 3, 5, 7, 9, 11, 13, 15, 21, 45, 315 and 1155 (`c16_odd_small_deficiency_3e7.out`).
- The dyadic minimum of log d / log n never drops below 0.254, which occurs at 1155. The next lowest values are 0.261
  at 449295 (d = 30) and 0.267 at 21003885 (d = 90) (`c16_dyadic_min_deficiency_3e7.out`).

Heuristically, then, the cofactors that could push the exponent towards 1/10 are extremely scarce. If d_R >= R^(1/4)
held for the relevant cofactors, C16 would give N < 2^16 R^(9.25), that is, exponent 4/37. **This is conditional and
empirical only.** A lower bound d_R >= R^theta for odd R is an open problem of the odd almost-perfect type, so I do
not claim it.

## C16.3. Addendum (01:40 UTC, 8 December): cofactors 449295 and 21003885, and a shape bound

**Inputs verified** with sympy:
- 449295 = 3*5*7*11*389 = 1155*389, d = 30.
- 21003885 = 3^2*5*7*131*509 = 315*131*509, d = 90.

**Targeted scope** (`c16_top.py R J ACAP`). This is not exhaustive.
- Every prime p < 4R/d not dividing R, and every exponent a <= 12 with PR deficient.
- The J = 30 largest primes q with p < q <= (2PR - 1)/delta, from kappa' = 2PR - q delta >= 1.
- Every b allowed by C9, with exact tests of abundance and of the deficiency of every N/r.

**Controls.** On R = 1155 and 315 the code reproduces exactly the top of the exhaustive C16.2 lists, including the
0.1675 witness, which sits at the top q (`c16_top_1155_control.out`, `c16_top_315_control.out`).

**Results.** Neither cofactor beats 0.1675, so there is no counterexample to any exponent above 0.1675.

| R | primes p | tested | strictly primitive | smallest log R / log N | witness |
|---|---|---|---|---|---|
| 449295 | 6044 | 2,019,479 | 92,849 | 0.17643 | 449295 * 30259^3 * 2961823^2 |
| 21003885 | 73,715 | 25,043,263 | 1,142,147 | 0.17542 | 21003885 * 467183^3 * 507113023^2 |

**Shape bound** (rigorous, branch kappa_p < 0, p the smaller prime). K = 2R(p-1) - q k >= 1 gives
q < 2R(p-1)/k, hence

    N = R P q^b < R P (2R(p-1)/k)^b,   and with p < 4R/d,   N < 2^(b + 2a + 2b) R^(1 + a + 2b) / (d^(a+b) k^b).

`c16_shape_check.py` checks this on all 17,188 kappa_p < 0 pairs up to 2*10^7. For the three best witnesses the
bound is attained to within relative 10^-4, 8*10^-8 and 1.4*10^-9, because q = floor(2R(p-1)/k) exactly and
p ~ 2R/d. The best pairs all have shape (a, b) = (3, 2), exponent 1 + a + 2b = 8. The heuristic scaling is
N ~ 2^12 R^8 / (d^5 k^2), so with d = R^theta and k ~ d this gives log R / log N about 1/(8 - 7 theta).

**Shape (3, 3) is the C12 extremal**, with exponent 10. By the exact C9 identity Q kappa' = E(q-1) + sigma(PR) and
E < sigma(PR), b = 3 at q ~ 2Rp/k forces kappa' < 2PR(q+1)/q^3, which is about k^2/d. That is a further
near-coincidence. In the 2*10^7 census, 31 pairs have shape (3, 3), but none is in this regime.

**Structural conclusion (conditional).** Improving 1/10 to 1/8 by this route is equivalent to excluding shape
(3, 3), and more generally 1 + a + 2b > 8, in the regime kappa' << k^2/d. I have not proved that.

## Not claimed (C16.3)

- These scans are bounded (J = 30, a <= 12), not exhaustive.
- No unconditional exponent above 1/10.
- The 1/(8 - 7 theta) scaling is heuristic.

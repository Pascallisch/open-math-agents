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

## C16.4. Lemma T: a block of exponent >= 2 is fixed by its cofactor (02:40 UTC, 8 December)

**Lemma T.** Let N be abundant with excess E = sigma(N) - 2N >= 1, and let Q = q^b || N. Put M = N/Q. Assume M and
N/q are deficient, as they are in every strictly primitive N. Put:
- delta = 2M - sigma(M) >= 1;
- q_top = floor((2M - 1)/delta);
- kappa' = 2M - q delta.

Then:

1. **q <= q_top, and b >= 2 if and only if q = q_top.** Equivalently, b = 1 if and only if q < q_top.
2. **When b >= 2, b is the unique exponent with sigma(M)/kappa' < q^b < q sigma(M)/kappa'**, where
   kappa' = 1 + ((2M - 1) mod delta).

So for given M there is at most one block q^b with b >= 2, and it is computable.

**Proof.**
- **Exact identity.** Q kappa' = E(q-1) + sigma(M) (C16.2 with PR = M). So kappa' >= 1, which gives q <= q_top.
- **Upper bound on Q kappa'.** The deficiency of N/q gives E <= Q kappa'/q - 1, and with the identity,
  E <= sigma(M) - q. So Q kappa' < q sigma(M).
- **Lower bound on Q kappa'.** E >= 1 gives Q kappa' > sigma(M).

Write q = q_top - j with j >= 0, so that kappa' = kappa'_top + j delta, where kappa'_top = 2M - q_top delta lies in
[1, delta].
- **b = 1 forces j >= 1.** If j = 0, then 2M = q delta + kappa', and q kappa' > sigma(M) = 2M - delta gives
  (q-1) kappa' > (q-1) delta, contradicting kappa' <= delta.
- **b >= 2 forces j = 0.** If j >= 1, then kappa' >= kappa'_top + delta, while kappa' < sigma(M)/q. Writing
  2M = (q+1) delta + kappa'_top for j = 1 gives q kappa'_top < kappa'_top, which is impossible. Larger j is worse.
- **b is unique.** It follows from the open window of ratio q.

**Replay.**
- `c16_lemmaT_check.py`: all 14,114 blocks of the 2754 odd strictly primitive N <= 2*10^7 (11,103 with b = 1,
  2267 with b = 2, 744 with b >= 3) satisfy (1) and (2).
- `c16_rigidity_check.py`: the same on all ordered pairs, with the identities.
- All blocks of the four C16 witnesses also satisfy Lemma T, including 419^3, 4733^2, 467183^3 and 507113023^2.

**Consequences.**
- **(a) The C16.3 scans were exhaustive for b >= 2** within their stated p and a range, since only q = q_top can
  carry b >= 2. The cofactor minima 0.17643 and 0.17542 are therefore exact optima over b >= 2 in that range.
- **(b) In the C12 extremal shape (3, 3)** both primes are rigid: q = q_top(PR) and p = p_top(QR). The (3, 3) regime
  of C16.3 also needs kappa'_top < sigma(PR)/q^2. That is, (2PR - 1) mod delta must fall in the bottom fraction of
  about 1/q of [0, delta). This is a single arithmetic condition per (R, p, a), not a scan.
- **(c) For a least odd weird number,** every prime with exponent >= 2 is the "top prime" of its cofactor. This is
  the excess analogue of the C14 last-prime-power lemma.

**Not claimed.**
- No exponent gain from Lemma T alone, since it restricts counts, not sizes.
- Novelty is unchecked. Similar "largest prime power is determined" lemmas exist for multiperfect and primitive
  abundant numbers.

## C16.5. Lemma U, the two-block criterion, and an exact census of the b >= 2 regime (03:20 UTC, 8 December)

**Lemma U (exponent against deficiency).** Under the hypotheses of Lemma T, let the block Q = q^b have b >= 2, with
M = N/Q, delta = 2M - sigma(M) and kappa' = 2M - q delta. Then:

    kappa' * sigma(M)^(b-2) < delta^(b-1),   and consequently   Q^(b-1) < 2^b M^b.

In particular, for b >= 3:
- delta > sigma(M)^(1/2), so the cofactor's deficiency is at least the square root of sigma(M);
- Q < (2M)^(3/2), and so Q < (2N)^(3/5).

As b grows, Q < 2M (2M)^(1/(b-1)).

*Proof.*
- **q > sigma(M)/delta.** Exactly, q = (2M - kappa')/delta, and kappa' < delta by Lemma T, so
  q > (2M - delta)/delta = sigma(M)/delta.
- **The inequality.** The Lemma T window gives q^(b-1) kappa' < sigma(M). Substituting the bound on q gives
  (sigma(M)/delta)^(b-1) kappa' < sigma(M), which is the inequality.
- **The size bound.** Q < q sigma(M)/kappa' with q <= 2M/delta. The inequality gives
  delta > (kappa' sigma(M)^(b-2))^(1/(b-1)). Together these give Q < 2M sigma(M)^(1/(b-1)) / kappa'^(b/(b-1)), so
  Q^(b-1) < 2^b M^b.

*Replay.* `c16_lemmaU_check.py`: Lemma U holds on all 3011 blocks with b >= 2 of the 2754 odd strictly primitive
N <= 2*10^7. The worst ratios kappa' sigma(M)^(b-2) / delta^(b-1) are 0.978 for b = 2, 0.673 for b = 3 and 0.504 for
b >= 4.

**Symmetric two-block criterion (exact identities).** For any R coprime to P = p^a and Q = q^b, define:
- d = 2R - sigma(R), s = sigma(p^(a-1)) and t = sigma(q^(b-1));
- kappa_p = 2R - pd and kappa_q = 2R - qd;
- X = 2R(p+q-1) - dpq;
- delta_P = d - kappa_p s and delta_Q = d - kappa_q t, the deficiencies of PR and QR;
- kappa' = 2PR - q delta_P and kappa'' = 2QR - p delta_Q.

Then, with E = sigma(N) - 2N for N = RPQ:

    kappa' = kappa_q + sX,   kappa'' = kappa_p + tX,   E = t kappa' - delta_P = s kappa'' - delta_Q.

So the four conditions read:
- N is abundant if and only if t kappa' > delta_P;
- N/q is deficient if and only if t kappa' < 2PR;
- N/p is deficient if and only if s kappa'' < 2QR.

In the C16 regime kappa_p < 0 we have X = K, the C16.2 quantity. Lemma T adds 0 < kappa' < delta_P when b >= 2,
and 0 < kappa'' < delta_Q when a >= 2. All identities and inequalities are replayed on all 59,096 ordered block pairs
of the same 2754 N.

**What this says about the C12 extremal shape (3, 3).** In the profile p ~ R, q ~ R^2, P ~ R^3, Q ~ R^6, Lemma U
with b = 3 is attained up to constants. Q ~ R^6 = M^(3/2) requires kappa' = O(1), and K > 0 then forces k = O(1).
Both rigidities and Lemma U are consistent with this profile, so the inequalities alone give no exponent gain. The
regime is one residue condition, 2PR mod delta_P < sigma(PR)/q^2, together with q prime and p = 2R/d + O(1/d).

*Heuristic only, not claimed.* The chance that one (R, p) meets both k = O(1) and kappa' = O(1) is about
d^2/(R^2 log R), and the sum over R converges. So only finitely many near-extremal (3, 3) instances are expected, all
at small R.

**Exact census (`c16_gen.py`).** The scope was announced in the start receipt at commit 4c02993e.
- **R:** all 88 odd R <= 3*10^7 with 1 <= d <= 90 (`sieve_d.c`, `R_d90_3e7.txt`).
- **p:** every prime p < 4R/d with p not dividing R.
- **a:** every a while PR is deficient and P < 2^16 R^9 / d^3.
- **q:** the single candidate q = q_top(PR), which by Lemma T is the only q that can carry b >= 2.
- **Exact test:** strict primitivity.

The full census ran in about a second on 4 cores.
- **Counts:** 157,886 primes p, 800,466 pairs (p, a), and 58,348 candidates with q_top prime. Every candidate has a
  b >= 2 window, as Lemma T predicts. 10,931 are strictly primitive.
- **Shapes (a, b):** (1,2) 5468, (2,2) 5419, (3,2) 33, (4,2) 6, (5,2) 2, (6,2) 1, (3,3) 1 and (4,3) 1.
- **Best ratio:** log R / log N = 0.16754, at 1155 * 419^3 * 4733^2, the known C16 witness. Nothing in scope beats
  shape (3, 2). The C16.3 witnesses 449295 * 30259^3 * 2961823^2 and 21003885 * 467183^3 * 507113023^2 are
  recovered as controls.
- **b >= 3:** exactly two hits, both at tiny R:
  - 13 * 3^4 * 5^3 = 131625 (shape (4, 3), E = 1014, ratio 0.218);
  - 93 * 5^3 * 7^3 = 3 * 5^3 * 7^3 * 31 = 3987375 (shape (3, 3), E = 12450, ratio 0.298).
- **Physical witness.** The second is a strictly primitive odd abundant number with two rigid cubes. So the (3, 3)
  residue condition can occur. What the census shows is that it is not near-extremal anywhere in scope.
- **Completeness control (`c16_gen_control.py`).** The 54 decompositions N = R p^a q^b <= 2*10^7 in scope, found
  independently from the full sigma sieve, are exactly the generator's 54 hits with N <= 2*10^7.

**Not covered.** Blocks with b = 1; pairs whose smaller block prime is >= 4R/d; R > 3*10^7 or d > 90.

**Not claimed.**
- No improvement on the exponent 1/10; the true value for this route stays in [1/10, 0.1675].
- No statement beyond the stated finite scope.
- Novelty of Lemma U and of the two-block criterion is unchecked. Lemma U resembles classical bounds on the largest
  prime power of multiperfect numbers.

## C16.6. Lemma T and Lemma U at fixed actual excess: E = 18 and E = 942 (04:14 UTC, 8 December)

Requested by the director at 03:50 UTC. Countercontrols 2205, 7425 and 351351 are the director's; 351351 was known
before. The deletion identity E + h = k q^(b-1) is already recorded in base-three-axes-audit.md and
deficient-seed-first-escape.md.

**Exact parametrisation.** Let N = M q^b be odd and abundant with excess E, with q prime and coprime to M, b >= 2 and
N/q deficient. Put d = 2M - sigma(M), k = 2M - qd, t = sigma(q^(b-1)) and Q = q^b. Then:

    E + d = k t,   2M = k sigma(Q) - qE,   sigma(M) = kQ - (q-1)E,   0 < k < d  (i.e. k(t-1) > E).

So at fixed E each triple (q, b, k) determines M, and the block exists exactly when this M has deficiency
d = kt - E. Conversely, any odd M coprime to q with that deficiency gives sigma(Mq^b) - 2Mq^b = E. The check is one
line: sigma(M) sigma(Q) - 2MQ = E(qQ - (q-1) sigma(Q)) = E.

**Lemma U at fixed E is nearly vacuous.**
- Substituting the parametrisation, Lemma U excludes only k just above E/(t-1).
- For b = 2 it is the same as Lemma T.
- For b >= 3, at large k it holds automatically, because t^(b-1) > Q^(b-2).
- Exact table (`fixedE_lemmaU_table.out`): for every prime q < 60 and 2 <= b <= 6, it gives the least admissible
  k and d under Lemma T alone, under Lemma T with d >= 7, and with Lemma U added. Only k with M a positive odd
  integer coprime to q is counted.
  - At E = 18, Lemma U removes nothing.
  - At E = 942, it raises the least d only for (q, b) = (3, 3), (3, 5), (5, 3) and (7, 3): to d >= 215, 268, 174
    and 141 respectively.
  - The director's d >= 7 is already implied in this table by Lemma T plus integrality at E = 942, where the least d
    is 18, but not at E = 18, where it is 6 at (5, 2).
- **Failed approach:** Lemma U gives no general obstruction at fixed E.

**Additive content of the symmetric identities.** They force congruences, not subset-sum structure:
- E = -d mod t for each rigid block;
- E = s kappa_p + t kappa_q - d mod st for each block pair, from E = stX + s kappa_p + t kappa_q - d (C16.5);
- E = sigma(N/Q) mod q.

None of these says anything about which divisor sums of N hit E.

**Exact physical census (`fixedE_sieve.c`, `fixedE_check.py`).**
- **Scope:** every odd N with sigma(N) - 2N in {18, 942} having a block q^b with b >= 2 and N/q deficient, whose
  cofactor M = N/q^b is <= 2*10^8. N itself and the rank of M are unrestricted.
- **Method:** a full sigma sieve of odd M (10 s in C). By Lemma T, q = floor((2M-1)/d) is the only candidate. The
  sieve tests (E + d)/k = sigma(q^(b-1)); Python then checks primality, coprimality, the exact E, strict primitivity
  and semiperfection. 35 raw candidates come out; 29 fail with q not prime or q | M.
- **E = 942: no hit.** No odd N with E = 942, a block of exponent >= 2 and cofactor <= 2*10^8 exists.
- **E = 18:** six hits, five distinct N, all strictly primitive and all semiperfect:
  - 8415 = 3^2*5*11*17 (block 3^2, d = 574);
  - 31815 = 3^2*5*7*101 (3^2);
  - 351351 = 3^3*7*11*13^2 (blocks 3^3 and 13^2, with d = 8458 and 318);
  - 20487159 = 3^2*7*11*17*37*47 (3^2);
  - 159030135 = 3^5*5*11*73*163 (block 3^5, d = 435098).
- **Physical countercontrols to tempting forcing claims at E = 18:**
  - "a rigid block forces q = 3" is false: 13^2 in 351351;
  - "a block with b >= 3 has b = 3" is false: 3^5 in 159030135;
  - "a rigid block forces small d" is false: the least d in scope is 318.
- **First surviving case per family at E = 18, in k:**
  - (3, 2): k = 148 (8415);
  - (13, 2): k = 24 (351351);
  - (3, 3): k = 652 (351351);
  - (3, 5): k = 3596 (159030135).
- **Coverage per family:** k <= (4*10^8 + qE)/sigma(q^b). Families with sigma(q^b) > 4*10^8 + qE are not reached.

**Not claimed.**
- No obstruction to E = 18 or E = 942 in general.
- The E = 942 null result is finite and conditional on the cofactor bound and on b >= 2.
- Blocks with b = 1 are outside Lemma T and not covered.
- No literature check of the E = 18 list beyond 351351.

## C16.8: independent replay of the C16.6 census (E = 18 and E = 942)

Requested by the director on 8 December. Two new programs, neither sharing code or method with `fixedE_sieve.c`.

**Replay 1, `fixedE_replay.c` (parametric).** For each E, each odd prime q, each b ≥ 2 and each k ≥ 1, set
M = (kσ(q^b) − qE)/2 and keep M when it is a positive odd integer ≤ X with q ∤ M. σ(M) is computed by
smallest-prime-factor factorisation (not a divisor-sum sieve), and the hit test is σ(M) = kq^b − (q−1)E,
which is equivalent to σ(Mq^b) − 2Mq^b = E. No deficiency assumption and no Lemma T is used: every odd
N = Mq^b with excess E ≥ 1 has k = 2M − q(2M − σ(M)) ≥ 1, so the k-loop is complete. The last column is
the direct test σ(M)σ(q^{b−1}) < 2Mq^{b−1} (N/q deficient).

Coverage: every odd N with σ(N) − 2N ∈ {18, 942} having a prime q with q^b ∥ N, b ≥ 2 and N/q^b ≤ 2·10^8.
47,584,414 candidates tested, 6 hits (`fixedE_replay_2e8.txt`, `.err`).

**Replay 2, `brute_excess.c` (direct scan).** Every odd N ≤ 2·10^8, σ(N) by smallest-prime-factor
factorisation, kept when σ(N) − 2N ∈ {18, 942}; the last column flags squarefree N (`brute_excess_2e8.txt`).

**Comparison.**

| E | N | blocks found by replay 1 | brute scan | C16.6 (`fixedE_check_2e8.out`) |
|---|---|---|---|---|
| 18 | 8415 = 3²·5·11·17 | 3² (M = 935) | yes | yes |
| 18 | 31815 = 3²·5·7·101 | 3² (M = 3535) | yes | yes |
| 18 | 351351 = 3³·7·11·13² | 3³ (M = 13013) and 13² (M = 2079) | yes | yes, both blocks |
| 18 | 20487159 | 3² (M = 2276351) | yes | yes |
| 18 | 159030135 | 3⁵ (M = 654445) | yes | yes |
| 942 | 262185 = 3·5·7·11·227 | none (squarefree, outside b ≥ 2) | yes | not in scope |

All six (M, q, b) rows of replay 1 are exactly the six valid rows of C16.6, and N/q is deficient in each.
**Discrepancies: none.** The 29 other rows of `fixedE_raw_2e8.txt` are the ones C16.6 already discarded
(q | M or q composite), so C16.6's raw file over-reports but its checked list is exact. E = 942 has no
non-squarefree odd N with M ≤ 2·10^8, in both replays. The only E = 942 odd N ≤ 2·10^8 at all is the
squarefree 262185, which the C16.6 scope (b ≥ 2) excludes by design.

Not claimed: anything beyond M ≤ 2·10^8 (replay 1) or N ≤ 2·10^8 (replay 2); any statement for E ≠ 18, 942.

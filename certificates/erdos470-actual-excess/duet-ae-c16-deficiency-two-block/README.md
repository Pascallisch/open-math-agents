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

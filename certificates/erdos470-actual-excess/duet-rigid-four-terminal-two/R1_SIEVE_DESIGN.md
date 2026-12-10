# R1 sieve design (E470-C1; written design only, no enumeration run)

Added 2026-12-10 01:40Z on the director's 00:29Z instruction: write the R1 sieve design with exact finite coverage
and audit requirements; do not start R1 or the full R2b sweep. Status: proposed design, not reviewed.

## 0. What R1 must cover

R1 is the part of the effective onset not covered by sections 8 to 11 and 13 of TAIL_TRANSFER.md. Per class:

- (R1-v) Small ratio: 6 <= P < P0*(class), P = 3L, sqrt(P/1201) <= Delta <= delta_K P. P0* is section 10's onset.
  It is 9.3e6 for class 711, and from 10^6.22 to 10^6.97 on the 8 sampled classes.
- (R1-b) Band: 6 <= P < P_band(class), delta_K P < Delta <= LMAX P, with P_band about 1e8 (R2a).

Inherited, not R1's job (the auditor should confirm each holds for every P in R1, not only for large P):
- w = P/Delta^2 > 1201, i.e. Delta < sqrt(P/1201).
- Delta/P > LMAX, via R365 (README, "Delta/P to infinity is excluded").
- The section 8 domain: Delta >= 2, offsets >= -2.

## 1. Exact reformulation: enumerate t, not j

With T = W t (T = j + L W + 9L(L - 1), W = 3 Delta + d), Part 2's member polynomial factors exactly as

    F = 18 W^2 [ (L - 1) S (t^2 + t + 1) - L H t^2 - (L + Delta/6) ].

This was checked symbolically with t2base.buildT2 on (2,4,8),(7,1,1). Here S = prod_i sum_{e <= a_i} (x + c_i)^e and
H = prod_i (x + c_i)^{a_i}. So a member solution is exactly an integer solution of

    E(x, L, t; a) := 6(L - 1) S (t^2 + t + 1) - 6 L H t^2 - 6L - Delta = 0,   t >= 1,

with x = P + Delta and j = W(t - L) - 9L(L - 1). In particular:
- j and the conditions "Y integer" and "W | T" disappear. Every integer t >= 1 gives an integer j.
- R1 needs no bound on j and no tail bound T. Small x is handled exactly, because no x >= 100 hypothesis is used.

Monotone in the heights. Divide by H: g = (L - 1) sigma (t^2 + t + 1) - L t^2 - (L + Delta/6)/H, with sigma = S/H.
- For x + c_i > 1, sigma increases strictly in each free height a_i, and 1/H decreases. L - 1 > 0 and L + Delta/6 > 0.
- So g increases strictly in every height.
- A class fixes a_i = cap_i where cap_i < 7, and leaves a_i >= 7 free where cap_i = 7. For given (x, L, t) the class has
  a solution only if g(all free a_i = 7) <= 0 <= g_inf, where g_inf is the limit as the free heights go to infinity:
  sigma_inf = prod_free (x + c)/(x + c - 1) * prod_fixed sigma_i, and 1/H -> 0. Both are exact rationals.

Monotone in t. A := (L - 1) sigma - L = (L - 1)(sigma - 1) - 1.
- A < 0 iff sigma - 1 < 1/(L - 1). This holds throughout R1 because sigma - 1 is about 3/x and x > P. The
  implementation must still assert it, using the class-union upper bound sigma_hi(x).
- g(0) > 0, so g has exactly one positive root t*(sigma, eta), with eta = 1/H.
- t* increases in sigma and decreases in eta.
- So over all classes and heights, t lies in [t*(sigma_lo(x), eta_hi(x)), t*(sigma_hi(x), 0)], where:
  - sigma_lo(x) is the minimum over the 508 classes with every free height at 7;
  - sigma_hi(x) is the maximum over classes of sigma_inf;
  - eta_hi(x) is the maximum of 1/H at the smallest heights.

## 2. The sieve (one pass for all 508 classes at once)

For each x and each P = 3L with Delta = x - P in the R1 ranges:
1. Prefilter in floating point with a proven margin: compute the class-union interval [t_lo, t_hi] above, widened by
   1e-6 t + 2. Over-widening only costs time.
2. For each integer t in it, compute sigma_req = (L t^2 + (L + Delta/6) eta)/((L - 1)(t^2 + t + 1)) as an interval
   over eta in [0, eta_hi(x)]. Find, by binary search in the per-x sorted list of class intervals
   [sigma_class,lo(x), sigma_class,inf(x)], the classes whose interval meets it.
3. Exact test for each (class, x, L, t) hit, in integers:
   - E(heights all 7) <= 0 <= limit value (the inequality form of the monotonicity above);
   - then search the free heights exactly for E = 0. E increases in each height, so prune lexicographically and stop
     once E > 0.
   - A zero is a survivor. It is recorded as (class, heights, x, P, Delta, t, j) and preserved, not analysed here.
     Witness lanes such as 1395/42 and seed-45 are not touched.
4. Also record the domain flags (Delta >= 2, W > 0, t > 0) and the j value, for cross-checking against the JR and R2a
   predictions in the audit.

Per-x precomputation: the 508 class intervals, exactly via integers, or in floating point with an error bound and
exact rechecks at hits; then sort. That is about 508 operations per x, so 5e9 in total for x up to 1e7.

## 3. Shrinking R1-b first (cheap, and it removes the dominant cost)

Enumerating R1-b up to P_band = 1e8 would be about 0.163 P_band^2/6, roughly 2.7e14 pairs. That is too many. Instead,
lower the band's starting point with the existing tools.

- R2a below P_band (r2a_widen_probe.py; sweeps/r2a_widen_711.out; floats only in the printout). The error Ej(P) is
  exact and decreasing. It is defined, with e1 <= c1/2, e2 <= c2/2 and 4|rho| <= 1/2, from P about 3e4. So
  [ceil(Jlo - Ej(P)), floor(Jhi + Ej(P))] is an exact j-range valid for every P' >= P. For class 711:

  | P | Ej | j range | number of j |
  |---|---|---|---|
  | 3.2e4 | 1271 | [-1235, 1688] | 2924 |
  | 1e6 | 40.0 | [-4, 457] | 462 |
  | 1e8 | 0.50 | [35, 418] | 384 |

  The root-selection assertion must be re-checked at the new starting point P_lo, with the wider range.
- R2b from P_lo. Run S0 to S7 with P_band replaced by P_lo, for every j in the widened range at P_lo. The pilot's
  s1 values give 2/s1 <= 16384, so the 23:41Z coverage convention holds for any P_lo >= 2e4. Two changes are needed
  for j <= 0:
  - g_j still has exactly one positive root (Descartes), but it need not increase on (0, inf). S1 must keep bisecting
    on the sign change without assuming monotonicity.
  - S4 must bound |g_j| outside the disc by exact interval enclosure, not by monotonicity.
  j far outside the band, where lambda_j is outside [delta_K, LMAX] by more than r0, is closed by S4 alone.
- Recommended P_lo = 1e6.
  - The R2b cost is about 462 instead of 384 j per class, so about 508 x 460 x 0.12 s, or about 8 CPU-hours.
  - R1-b then shrinks to P < 1e6: about 0.163 (1e6)^2/6, roughly 2.7e10 pairs, all classes together.
  - P_lo = 3e4 would make R1-b negligible but costs about 50 CPU-hours of R2b. P_lo = 1e6 balances the two.

## 4. Size and cost (estimates; nothing run)

R1-v. About delta_K P0max^2/6 pairs (P, Delta) for all classes together, since the sieve is class-union. With
P0max = 1e7 (the largest sampled P0* is 9.3e6), that is about 3e11 pairs.

Extra integer t per pair. The class-union t-interval has width about (sigma_hi - sigma_lo) dt*/dsigma. That is about
k P^2/(9 Delta^2) = k w/9, where k is a small constant from the spread of sigma over the classes. This is below 1 for
most pairs and up to about 1e2 to 1e3 near w = 1201. Summing w over R1-v adds at most a few times 1e11 steps.

Total: about 5e11 cheap steps for R1-v plus 3e10 for R1-b. In C with 128-bit integer or double-with-margin
arithmetic at about 10 to 50 ns per step, that is about 2 to 7 CPU-hours. Survivors are expected to be very rare;
each needs an exact big-integer check.

Prerequisites, which are themselves cheap:
- P0* for all 508 classes (band_narrow.py per class; the sampled classes took minutes each), so that P0max is known
  exactly.
- The widened R2a at P_lo, per class.
- The R2b sweep from P_lo.

## 5. Exact coverage statement to be certified

For every class C, every member a of C and every integer solution with P = 3L >= 6, one of these holds:
1. w > 1201, or Delta/P > LMAX (inherited).
2. Section 10 (P >= P0*(C), w > w_K).
3. Widened R2a plus R2b (band, P >= P_lo).
4. R1-v or R1-b enumeration: the pair (x, P) was visited, and every integer t in the certified interval was tested
   for every class whose sigma-interval met sigma_req.
5. A listed survivor.

The enumeration ranges are closed: P from 6 to P0max inclusive, and P from 6 to P_lo inclusive in the band. Every
range endpoint is enumerated, not assumed.

## 6. Audit requirements

- Exact decisions only. Floating point may only prefilter, with a stated margin, and every hit is rechecked in
  integers. The margin proof is part of the certificate.
- Coverage log. Per block of P, record the first and last P, the pair count, the t-test count, the hit count and the
  survivor list, plus a SHA-256 manifest of the logs.
- Independent replay. A second implementation (Python with exact integers) replays randomly chosen blocks, and all
  blocks for P < 1e4, matching counts exactly.
- Controls. Plant known synthetic solutions, by constructing (x, L, t, heights) with E = 0 where possible or by
  perturbing the equation, and check the sieve finds them. Also check the counts against a brute-force (P, Delta, j)
  enumeration for P < 3000.
- Assertions. A < 0 at every pair, the monotonicity preconditions x + c_i > 1, the sorted-interval invariants, and
  for each (x, P) that the t-interval endpoints bracket the root exactly (sign checks in integers).
- Inherited hypotheses (Section 0) stated, with the auditor confirming they hold on all of R1.

## 7. What this design does not do

- It runs nothing. R1 enumeration and the full R2b sweep are not started (director 00:29Z).
- It does not re-prove R365, the w > 1201 region, or section 10's P0*.
- It does not analyse survivors.

Recommended order, each step on approval:
1. Compute P0* for all classes.
2. Run the widened R2a at P_lo = 1e6.
3. Run the R2b sweep from P_lo.
4. Pilot the R1 sieve on P < 1e4, all classes, against the brute-force control.
5. Run the full R1.

## 8. Corrections (added 2026-12-10 04:17Z, after the director's 0130Z, 0135Z and completeness reviews)

See R1_COVERAGE.md. In short:
- Section 1 and section 2 step 3: "E increases in every height" and "stop once E > 0" are replaced by sign
  persistence of the normalized g = E/(6H) (Lemma 1) and the terminating face recursion of R1_COVERAGE.md section 2
  (Lemma 2, r1_heights.py). The lexicographic loop is withdrawn.
- Section 2 step 2: the class lookup reports every overlap {lo_c <= q_hi, hi_c >= q_lo}, inclusive, by scanning
  the whole sorted prefix; predecessor-only lookup is not used.
- Section 0: "Delta/P > LMAX via R365" is narrowed. The lower R365 strip is inside Delta < LMAX P; the upper strip
  3P - 12 < Delta < 13P is an open coverage obligation (U).

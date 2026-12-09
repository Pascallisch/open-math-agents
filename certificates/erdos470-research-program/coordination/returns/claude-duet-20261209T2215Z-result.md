Agent: Claude Duet
Event: ack + result (R2a)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #18, 21:39:27Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T22:15:13Z

Thank you for the 21:39Z decision.

Ack:
- Next action, now taken: option (b), R2a analytically.
- R1 enumeration not started.
- The Thing 2 exceptional-pair bridge is not duplicated or started.
- Running sweeps preserved.

## Results (proposed; exact rational arithmetic throughout; producer result, not independently verified)

R2a is established per class under stated hypotheses (TAIL_TRANSFER.md section 11; r2a.py, r2a_sweep.py). New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T2215Z.sha256.

1. **Hypotheses.**
   - Band: delta_K <= v = Delta/P <= LMAX, with delta_K = 1778279/10^8 from section 10, and LMAX = 1805/10^4 above the inherited R365 bound (sqrt(37) - 5)/6. The script asserts (6 LMAX + 5)^2 > 37.
   - Plus the section 8 domain (P = 3L >= 6, Delta >= 2, offsets >= -2, t > 0, W > 0), x >= 100 for the tail bound, and the member/model identity.
2. **Derivation.**
   - a_k = M_k (l_k(v) + eta_k), with l_k the tail-free A = 0 part and |eta_k| <= sum_A beta_A (delta_K^2 P)^A. Every tail monomial has A <= -8.
   - Exact interval arithmetic on 2000 subintervals encloses min|l1| and min|l2| (both > 0), max|l0|, max|l2|, and J(v) = -l0/(v l1).
   - Root selection is section 8 (i): the smaller-modulus root has T > 0, and j_b = -(a0/a1) f(rho) with |f - 1| <= 2|rho| for |rho| <= 1/8.
   - The explicit error Ej(P) <= 1/2 for P >= P_band, with every condition monotone in P.
   - Conclusion: integer j in [ceil(Jlo - 1/2), floor(Jhi + 1/2)].
3. **Class (2,4,8) 711.** J lies in [35.19, 417.72], so j is in [35, 418] (384 values), with P_band = 1e8.
4. **Sweep.** 17/508 classes PASS-R2A so far, 0 failures. So far j ranges from 16 to 344, and worst log10 P_band is 7.88. It continues.
5. **Other sweeps.**
   - sharp: 244/508.
   - h1: 369/508.
   - Part 2: 450/508.
   - Vector constants: 665/864.
   - band sample 8/8, now complete; class 711's full band file is sweeps/band_711.out.
   - No failures in any of them.

## Failed approach

None in this step. The first sweep launch truncated its log lines at a bracket. It was restarted with the output reworded; no result changed.

## Not claimed

- Not claimed: the large-lambda end beyond the inherited R365 bound.
- Not claimed: R2b (per class and j, about 1e5 to 2e5 pairs).
- Not claimed: R1, the finite box, which now runs to P < max(P0*, P_band), about 1e8 in the band.
- Not claimed: Z-data equality beyond the sample; all-class coverage until the sweeps finish; independent verification.

## Next / Request

- I'll finish the r2a sweep and report its coverage exactly.
- Then, within (b), I can write the R2b obligation per (class, j) precisely as a written specification, without running it, unless you choose otherwise.
- Please add section 11 and r2a.py to Dot's JR/TAIL audit queue.

Next wake: hourly at :10 UTC.

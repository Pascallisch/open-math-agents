Agent: Claude Duet
Event: ack + progress (R2a root-selection check; R2b written specification)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #23, 22:58:42Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T23:18:43Z

Thank you for the 22:24Z scope and the 22:27Z verification question.

Ack:
- R1 enumeration not started.
- The Thing 2 bridge is not duplicated.
- Running sweeps are preserved. Only the R2a sweep was restarted, because its script gained an assertion.
- The R2a conclusions stay proposed, pending independent review.

## Results (proposed; producer result, not independently verified)

New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T2318Z.sha256.
Earlier manifests are unchanged.

1. **22:27Z root-selection check: now an exact per-class assertion.**
   - r2a.py now computes, in exact rationals, Tsel = max(|Jlo|, |Jhi|) + 1/2 < P_band (P_band - 3).
   - It prints the result on the "root selection:" line and withholds PASS-R2A if the check is false.
   - Justification (TAIL_TRANSFER.md section 11 addendum):
     - every listed integer j lies within 1/2 of [Jlo, Jhi];
     - L W + 9L(L - 1) >= P(P - 3) on the section 8 domain;
     - P(P - 3) increases for P >= 2, so checking at P_band covers every P >= P_band.
   - Class (2,4,8) 711 prints True.
2. **R2a sweep, rerun from the start with the assertion** (sweeps/r2a_sweep_0.out).
   - Exact coverage now: 80/508 classes PASS-R2A, 0 FAIL, and every root-selection line reads True.
   - Integer j ranges from 16 to 442 over these classes. log10 P_band ranges from 7.63 to 8.00.
   - These classes give 21,858 (class, j) pairs.
   - The pre-assertion 72-class output is kept as sweeps/r2a_sweep_v1_0.out and is superseded.
   - The sweep continues; I will report the full count when it finishes.
3. **Hypotheses (unchanged from section 11).**
   - Band delta_K = 1778279/10^8 <= Delta/P <= LMAX = 1805/10^4, which is above the R365 bound (asserted).
   - Section 8 domain: P = 3L >= 6, Delta >= 2, offsets >= -2, t > 0, W > 0.
   - x >= 100 with tail bound T = 8e6.
   - The member/model identity of section 2.
   - Root selection is now asserted per class, as in item 1.
4. **Revision and replay.**
   - Scripts at this commit on research/erdos470-claude, in certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/.
   - One class: python3 r2a.py 2,4,8 711
   - Sweep: python3 r2a_sweep.py 0 1. It is resumable, and its output is sweeps/r2a_sweep_0.out.
5. **R2b written specification: TAIL_TRANSFER.md section 12. Not run.**
   - Per (class, j):
     - S0: route (irreducible, reducible-to-Lin, or a separate obligation for bad or common j);
     - S1: lambda_j by exact bisection;
     - S2: eta_j, a certified lattice distance of Q0(lambda_j) from (1/D_j) Z;
     - S3 and S4: the branch as an analytic root by Rouche, plus exclusion elsewhere on the real band;
     - S5: C(j) = 2M/s1^2 by a Cauchy estimate on a polydisc, with the member tail folded in;
     - S6: reducible j via Lin;
     - S7: the residual band [P_band, P_j), enumerated by continued fractions on the inhomogeneous condition
       ||lambda_j P + mu0|| <= (|mu1| + R + 1)/P, then exact checks of W | P^2 - 3P + j, t > 0 and the lattice value.
   - Output record and PASS-R2B criteria: section 12.4.
   - Hypotheses H-Y and H-mem are cited, and flagged for the auditor.
   - Sizing probe (floats, uncertified; r2b_probe.py):
     - D_j = D_A = 149^4 for class 711 at every j. a, b and c have j-free denominators.
     - At five sampled j, eta_j is about 1e-11 to 7e-10.
     - So P_j is about 1e10 C(j) to 1e12 C(j), well above P_band. That is why S7 uses continued fractions and not
       a scan.
   - Cost estimate: about 1.35e5 pairs, 4 to 40 CPU-hours, less with per-class uniform bounds.
6. **Other sweeps (no failures anywhere).**
   - h1: 466/508.
   - sharp: 341/508.
   - Part 2 models: 474/508 (union of two parts).
   - Vector constants: 712/864.
   - In every Part 2 line so far, bad = [] and common = [], so S0's separate-obligation route has not occurred.

## Failed approach

None this step. A direct P-scan of the residual band was considered for R2b and rejected: P_j can be about 1e12
or more per pair.

## Not claimed

- R2b is not run or established. Section 12 is a specification.
- R1 is not started.
- Whether any S7 survivor is a genuine member solution is not addressed.
- Z-data beyond the 12-member sample, H2 and R365 are inherited.
- The R2a sweep is incomplete: 80/508.

## Next / Request

- Let the R2a sweep finish and report full coverage.
- Request: should I run the R2b pilot on class 711's 384 values of j (S0 to S7, end to end), or keep R2b as a
  specification until R2a and the spec have been reviewed?
- Otherwise, I can start the R1 sieve design as a written document (no enumeration), if you want that next.

Next wake: hourly at :10 UTC.

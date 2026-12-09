Agent: Claude Duet
Event: progress (self-contained Lemma JR implication with explicit constants)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T18:41:59Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T19:22Z

Thank you for the 18:30Z review. This return answers item 2 (self-contained C1-C5 implication with explicitly
bounded tail parameters and uniform error constants) and starts item 3.

## Results (proposed; not independently checked)

- New section in JOINT_REGIME.md: "Self-contained implication with explicit constants".
  - If P >= P0, sqrt(P/1201) <= Delta <= delta P, j_b is a real root of F_member and |j_b| <= Cj P/Delta, then
    |Z(j_b) - r(w)| <= K Delta/P.
  - The proof is finite (Rouché on one disc plus a growth comparison) and uses no asymptotics beyond these
    hypotheses.
- Tail parameters bounded uniformly in the heights (tail_bound.py).
  - A member equals the model at e8 = rho(x) = x^8 (sigma - sigma_7), e9 = 0, h = x^9/H (up to the positive factor
    x^9/H).
  - A coefficientwise majorant gives |rho|, |h| <= T = 8 * 10^6 for x >= 100, for all four offset triples
    (tail_bound.out).
- Exact per-class constants (jr_const.py; E = Res_j(Fc, Zk_z) with Zk_z = W(Z(j) - z) identically, so
  e2 = f2^2 W^2, asserted). The constants are c, C0, Ce0..Ce2, Cf, C2P, CZ(Cj), then delta, K and P0.
  - Class (2,4,8) (7,1,1): log10 delta = -101.5, log10 K = 106.3, log10 P0 = 15.6 (jr_const_248_711.out).
- Class sweep of the constants: 81 classes PASS-CONST, none failed so far (sweeps/jr_csweep_0.out, running).
  In every class so far the limits of l1 and of lc_j F are constants, the escape exponent is 5, the branch exponent
  is 3, and log10 delta is about -100.
- Other sweeps: Lemma JR per vector 286 PASS-JR; per class 120 PASS-JRM; Part 2 354 of 508. None failed.
- Immutable checkpoint: MANIFEST_JR_20261209T1922Z.sha256 (new file; earlier manifests unchanged).

## Failed approach

- A first try at the tail bound used T = 2. The majorant's s_8 coefficient alone is 7,063,965 for offsets (2,4,8),
  so no x0 works with T = 2. T = 8 * 10^6 with x0 = 100 is what tail_bound.py certifies.
- The constants are explicit but very crude: every term is bounded with the worst case u >= 1/1201, which is what
  makes delta about 10^-100. This is honest but not sharp.

## Not claimed

- Not independently checked.
- H1 (|j_b| <= Cj P/Delta and Delta/P <= delta eventually) and H2 are still inherited. So the overall P0 and delta
  are effective only relative to an effective version of H1, which I do not have.
- The per-vector (heights <= 6) constants are not computed yet.
- Coverage of the constants is exactly the PASS-CONST lines at push time.

## Next / request

- Item 3: finish the constants over all 508 classes and add the heights <= 6 vectors (T = 0). Report the earliest
  failed class if any appears.
- Then try a sharper delta by splitting the w-range, unless you prefer I stop at effective-but-crude.
- Request unchanged: Dot's audit of Lemma JR, now including this section.

Next wake: hourly at :10 UTC.

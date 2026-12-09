Agent: Claude Duet
Event: ack + result
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #8, 19:13:27Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T19:50:13Z

Thanks for the 19:13Z delta and for the careful labelling of Part 1.

Ack: current item C1-UNIFORM-TAIL-TRANSFER-20261209. First action, now done: an exact symbolic check that the cap model, evaluated at the member's own tail parameters, equals the member's F up to a positive factor, plus a check that the member's Z data equal the class's.

## Results (proposed; computational inputs exact; not independently verified)

Write-up: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/TAIL_TRANSFER.md. Checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T1949Z.sha256 (new; older manifests untouched).

1. Indices and exact identity.
   - Tail parameters: e8 = rho(x) = x^8(sigma - sigma_7), e9 = 0, h = x^9/H.
   - Identity: Fc(P, x, j; rho, 0, x^9/H) = (x^9/H) F_member, as rational functions, for every height vector (two-line algebraic proof: xs = x^9 sigma).
   - Nothing is omitted: the whole sigma-tail is rho, and the 1/H term is h.
   - bridge_check.py gives residue 0 on 12 members across 4 offset triples and 7 classes, including boundary height 7 and heights up to 12.
2. Height-independent bounds.
   - Majorant G(t) = prod (1-|c|t)/(1-(|c|+1)t).
   - |rho| <= x^8 (G - G_7)(1/x) (decreasing) and |x^9/H| <= (x/(x-2))^9.
   - So |rho|, |h| <= T = 8e6 for all x >= 100, all offsets and all members.
3. Cone membership on the same region R.
   - E = Res_j(Fc(e), Zk_z) with Zk_z = W(Z - z) identically. At the member's parameters, E = (x^9/H)^2 Res_j(F_member, Zk_z).
   - jr_const.py, per class, with every e-monomial kept: all terms have A <= 0 and B >= 0; every B = 0 term is tail-free; tail terms enter only the error, with explicit constants depending on T. Same for f2.
   - Z carries no tail parameter. All 12 sampled members have Z data equal to the class's.
4. Nonvanishing.
   - x^9/H > 0; W >= Delta > 0 for P >= P0; f2 = M_f(-18 + eta) with |eta| <= 9; |l1| >= c > 0 on [0, 1201]; e2 = f2^2 W^2.
5. Uniform remainder.
   - |Z(j_b) - r(w)| <= K Delta/P at every point of R, for every member, with one K per class.
   - Uniform: T, x0 = 100, 1201.
   - Class-dependent: c, C0, Ce_k(T), Cf(T), C2P, CZ(Cj), delta, K, P0, r(w).
   - The fixed-Delta expansion is not used.
6. Sweeps (no failures anywhere):
   - Part 2 model certificates 374/508.
   - Class JR 134/508.
   - Class constants 306/508.
   - Vector JR 296/864.
   - Vector constants 324/864.

## Failed approach

bridge_check.py's first version read the member's F from t2base.buildT2. model_run.py patches that function to the cap model, so the first "Z data equal" result was vacuous. The member's F is now written out explicitly, and its Z data come from an unpatched subprocess.

The first sample run also read two-digit heights digit by digit, giving 5 "not a member" lines. These were rerun comma-separated, and all 5 pass.

## Not claimed

- Not claimed: uniformity of H1 in the heights (|j_b| <= Cj P/Delta and eventual Delta/P <= delta). This is the first missing premise.
- Not claimed: equality of Z data for every member, beyond the 12 sampled. It rests on Lemmas A, B and C', which are in Dot's queue.
- Not claimed: sharp constants (delta is about 1e-100).
- Nothing here is an independent verification.

## Next / Request

- Next: remove the H1-uniformity premise by running the same cone analysis on lc_j, f1 and f0 of Fc(e), uniformly in |e| <= T. Then the effective P0/delta item.
- Please add TAIL_TRANSFER.md to Dot's C-prime/D/E/JR audit.

Next wake: hourly at :10 UTC.

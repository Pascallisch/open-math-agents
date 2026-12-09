# C1-UNIFORM-TAIL-TRANSFER-20261209: from the cap-7 model to every member of a class (E470-C1, proposed)

Codex's 19:08Z assignment: a self-contained bridge from each finite cap model to every actual height in its class.
It asks for:
- exact normalized indices;
- tail parameters with explicit bounds independent of the heights;
- their contributions to F, the resultant coefficients and Z lying uniformly inside the weighted cone on the same
  joint region;
- denominators and nonvanishing, boundary heights and the 1/H term kept;
- which constants are class-dependent and which uniform;
- a uniform O(Delta/P) remainder.

Status: proposed, computational inputs exact, not independently checked. Builds on JOINT_REGIME.md (section
"Self-contained implication with explicit constants").

## 1. Indices

- A class is (offsets c = (c1,c2,c3), caps kappa) with kappa_i in 1..7 and some kappa_i = 7.
- A member has heights a with a_i = kappa_i where kappa_i < 7 and a_i >= 7 where kappa_i = 7. So N = sum a_i >= 9, and
  the boundary height a_i = 7 is included.
- Variables: P, Delta, x = P + Delta, j, L = P/3, W = 3 Delta + d, T = L W + 9 L (L - 1) + j.
- k, h and m come from masks(c, a), which reads only whether a_i >= 2 and a_i >= 3, so they are the class's. Then
  d = 9 - k.
- The member's F (t2base.buildT2) is F_a = 18((L-1) S (T^2+TW+W^2) - L H T^2 - W^2 (L + Delta/6)), with
  H = prod (x+c_i)^a_i, S = prod sum_{i<=a_i} (x+c_i)^i, sigma = S/H. So F_a = 18 H G_a with
  G_a = (L-1) sigma (T^2+TW+W^2) - L T^2 - W^2 (L + Delta/6)/H.

## 2. Tail parameters and the exact identity

- The model is Fc(P, x, j; e8, e9, h) = 18((L-1) xs (T^2+TW+W^2) - x^9 L T^2 - h W^2 (L + Delta/6)), with
  xs = x^9 sigma_7 + e8 x + e9. Here sigma_7 = sum_{k<=7} s_k x^-k, and s_k for k <= 7 depends on min(a_i, k), so it
  is the class's.
- Set e8 = rho(x) := x^8 (sigma - sigma_7), e9 = 0 and h = x^9/H. Then xs = x^9 sigma, so Fc = 18 x^9 G_a, and

      Fc(P, x, j; rho(x), 0, x^9/H) = (x^9/H) F_a        (exact identity of rational functions).

- Nothing is omitted: the whole sigma-tail is rho, and the 1/H term is h. Algebraically, xs = x^9 sigma gives
  Fc = 18 x^9 G_a = (x^9/H) F_a, for every height vector. bridge_check.py also verifies the identity with residue
  exactly 0 on 12 members across the 4 offset triples and 7 classes, including boundary height 7 and heights
  8, 9, 10, 11 and 12 (bridge_run.out, bridge_run2.out; the 5 "not a member" lines in bridge_run.out come from
  two-digit heights being read digit by digit, and bridge_run2.out reruns those 5 cases comma-separated).
- Explicit bounds, independent of the heights (tail_bound.py, tail_bound.out). With t = 1/x, sigma is majorized
  coefficientwise by G(t) = prod (1-|c_i|t)/(1-(|c_i|+1)t).
  - So |rho(x)| <= x^8 (G - G_7)(1/x), which decreases in x.
  - Also |x^9/H| <= (x/(x-2))^9 for x >= 3.
  - For x >= 100: |rho|, |h| <= T = 8 * 10^6 for all four offset triples and every member.

## 3. Z is the class's

- Z = A3 - aP - b Delta - kappa2 j^2 - kappa1 j - c Y, with Y = (P^2 - 3P + j)/W.
- A3, a, b, c, kappa2, kappa1, kappa0, d and m are computed by the pipeline from s_1..s_6 and the branch data, which
  Lemmas A, B and C' show are the class's (audit pending).
- bridge_check.py also recomputes them for each of the 12 sampled members in the unpatched pipeline (../t2), and
  all are equal to the class's. That is a sample, not a proof for every height. So Z(P, Delta, j) is one rational function for the whole class, and it carries no tail
  parameter.

## 4. Cone membership of the tail contributions, on the same region

- Region R: P >= P0, sqrt(P/1201) <= Delta <= delta P. This is the same for every member; x >= P >= 100.
- Zk_z := W (A3 - aP - b Delta - kappa2 j^2 - kappa1 j - z) - c (P^2 - 3P + j) = W (Z(j) - z), identically.
- E(P, Delta, z; e) := Res_j(Fc(e), Zk_z) is a polynomial in (P, Delta, z, e8, e9, h).
- At e = (rho, 0, x^9/H), Res_j(Fc, Zk_z) = (x^9/H)^2 Res_j(F_a, Zk_z), so its z-roots are Z at the member's two
  j-roots whenever lc_j Fc != 0.
- jr_const.py checks exactly, per class, with every e-monomial kept:
  - every term has A = p + q <= 0 and B = -2p - q >= 0 relative to the tail-free vertex M;
  - every term with B = 0 is tail-free, so all tail contributions to the resultant coefficients are strictly inside
    the cone and enter only the error, |tail part| <= sum |coef| T^deg 1201^-A v;
  - the same holds for f2 = lc_j Fc (tail strictly inside; limit -18).
- F enters the proof only through E and f2, and Z has no tail. So no separate statement about F's other
  coefficients is needed.

## 5. Denominators and nonvanishing

- x^9/H > 0, since x + c_i >= x - 2 > 0.
- W >= Delta > 0 when Delta >= |d|/2, which P0 >= 1201 d^2/4 ensures.
- f2 = M_f (-18 + eta) with |eta| <= Cf(T) v <= 9.
- |l1| >= c > 0 on w in [0, 1201].
- e2 = f2^2 W^2 != 0 (asserted identity).

## 6. Uniform remainder and which constants depend on what

For every member a of the class and every (P, Delta) in R with a real root j_b of F_a satisfying
|j_b| <= Cj P/Delta:

    |Z(j_b) - r(w)| <= K Delta/P,    w = P/Delta^2.

This is a bound at every point, with K independent of the member and of the point, not a limit.

- Uniform over all classes and members: T = 8 * 10^6, x0 = 100, the constant 1201 (H2), and the formulas.
- Class-dependent: c, C0, Ce_k(T), Cf(T), C2P, CZ(Cj), delta, K, P0, and r(w). They are computed exactly by
  jr_const.py (sweeps/jr_csweep_0.out).
- Inherited, not effective here: Cj, and the fact that solutions eventually satisfy |j_b| <= Cj P/Delta and
  Delta/P <= delta (H1, the zero regime of the ratio theorem). Its uniformity over the members of a class is not
  established here.

## 7. First missing premise

H1's uniformity in the heights: the bound |j_b| <= Cj P/Delta and the eventual Delta/P <= delta, with constants
independent of the member. A possible removal: apply the same cone analysis to lc_j, f1 and f0 of Fc(e) to show
directly that one j-root is O(P/Delta) and the other of order P^2, uniformly in |e| <= T. This is not done.

Second open input, which is not computational here: that the Z data are the class's for every member, not only the
12 sampled. This rests on Lemmas A, B and C' (s_k for k <= 6 depends only on min(a_i, k), and the branch data use
nothing beyond s_6). They are in Dot's audit queue.

## Replay

    cd t2m   # scratch layout: t2m holds model_cert_fast.py, model_run.py patches; ../t2 holds the unpatched pipeline
    python3 bridge_check.py 2,4,8 711 911          # BRIDGE-OK; two-digit heights comma-separated: 2,4,8 711 12,1,1
    ./bridge_run.sh; ./bridge_run2.sh              # the 12-member sample
    python3 tail_bound.py                          # T = 8e6 at x0 = 100
    python3 jr_const.py 2,4,8 711                  # PASS-CONST, tail terms strictly inside the cone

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

## 8. Removing the root part of H1 (added 2026-12-09 19:55Z; proposed)

This shows that the bound |j_b| <= Cj P/Delta holds uniformly, with no input from the ratio theorem beyond t > 0.

(i) Which root, exactly, uniformly in the heights.
- For a member a, F_a = A T^2 + B T + C, with T = W t = j + L W + 9 L (L - 1), and:
  - A = (L-1) S - L H;
  - B = (L-1) S W;
  - C = W^2 ((L-1) S - L - Delta/6).
- Domain (corrected 2026-12-09 20:12Z, after the director's 20:03Z qualification): P = 3L with L a positive
  integer and P >= 6 (so L >= 2), Delta a positive integer with Delta >= 2, x = P + Delta, every offset c_i >= -2,
  and N = sum a_i >= 9. The earlier wording "P > 3" over real P was wrong: the director exhibits a non-integer
  P = 3 + 10^-12 with Delta = 2 where C < 0. In the physical setting P is a multiple of 3, and P > 3 gives P >= 6.
- Claim: on this domain, A < 0 < C. Proof:
  - A < 0. sigma = S/H = prod_i sum_{k<=a_i} (x+c_i)^-k < prod_i (x+c_i)/(x+c_i-1) <= (y+1)^3/y^3, with
    y = x - 3 >= P - 1 >= 5 (using x + c_i - 1 >= x - 3 > 0). A < 0 is sigma < L/(L-1) = P/(P-3) = 1 + 3/(P-3),
    and P - 3 >= 3 > 0. Since y = P - 3 + Delta, 3/(P-3) - 3/y = 3 Delta/((P-3) y). So it suffices that
    3/y^2 + 1/y^3 <= 3 Delta/((P-3) y), i.e. (P-3)(3y+1) <= 3 Delta y^2. That follows from P - 3 < y and
    3y + 1 <= 3 Delta y, which holds for Delta >= 2 (since y >= 1).
  - C > 0. C = W^2 ((L-1) S - L - Delta/6) with W = 3 Delta + d != 0 (below). L >= 2 gives (L-1) S >= S >= H >=
    (x-2)^9, and x >= 8 gives (x-2)^9 >= 6^8 (x-2) > x > L + Delta/6. So C > 0 strictly.
- So C/A < 0: the two T-roots are real, nonzero and of opposite signs, and A != 0 keeps the quadratic of degree 2.
- The terminal prime t is positive and W > 0, so the solution has T = W t > 0: it is the positive T-root.
- W > 0: W = 3 Delta + d with d = 9 - k a class constant, and Delta > |d|/3 on the region (Delta >= sqrt(P/1201)
  and P > 1201 d^2/4, which is part of P0).
- This uses the actual S and H, so no tail bound is needed.

(ii) Size of that root.
- Write the model's j-coefficients as Fc(e) = a2 j^2 + a1 j + a0, with |e| <= T.
- h1_root.py checks exactly, per class, that each a_k = M_k (L_k(w) + eps_k), with:
  - every monomial in the cone;
  - every B = 0 term tail-free;
  - |eps_k| <= Ce_k(T) v;
  - M0/M1 = P/Delta.
- For class (2,4,8) 711: M0 = P^11, M1 = P^10 Delta, M2 = P^8 Delta, L0 = 136 = 2m, L1 = L2 = -18.
- Constants: c1 = min |L1| and c2 = min |L2| on w in [0, 1201] (both must be > 0); C0 = max |L0|, and C0' = C0 if
  C0 > 0, C0' = 1 if L0 = 0 (zero constant handled explicitly). A zero Ce_k imposes no condition.
- For v <= delta_h = min(1, c1/(2 Ce1), c2/(2 Ce2), C0'/Ce0): |a1| >= (c1/2) M1 > 0, |a2| >= (c2/2) M2 > 0 (the
  model's j-quadratic keeps degree 2), and |a0| <= 2 C0' M0.
- Both roots are real by (i), so the root of smaller modulus satisfies |j_s| <= 2|a0/a1| <= Cj P/Delta, with
  Cj = 8 C0'/c1 (from j_s = 2 a0/(-a1 -+ sqrt(a1^2 - 4 a0 a2)), the sign chosen so the denominator has modulus
  >= |a1|).
- Then T(j_s) >= P(P-3) + P(3 Delta + d)/3 - Cj P/Delta > 0 strictly once P > Cj + 3 + |d| (we take
  P >= Cj + 4 + |d|).
- Only one T-root is positive, so j_b = j_s and |j_b| <= Cj P/Delta. This holds for every member, uniformly.

Combined constants.
- delta* = min(delta, delta_h).
- P0* = max(P0 with CZ(Cj = 8 C0'/c1), Cj + 4 + |d|, 4806), and the statement uses P >= P0*. P >= 4806 > 4 * 1201
  gives Delta^2 >= P/1201 > 4, so Delta > 2 strictly. P0 includes P > 1201 d^2/4, so Delta > |d|/2 and W > 0.
- Resultant degree (director 20:07Z/20:08Z): jr_const.py asserts deg_j Fa = deg_j Zk = 2 before forming the fixed
  quadratic Sylvester expression, so every class that passes has kappa2 != 0. h1_root.py also prints kappa2 and
  requires it nonzero. W != 0 is shown above.
- K is unchanged.
- C2P and CZ were bounded with jr_const's delta >= delta*, so they remain valid.
- Class 711: Cj = 60.4 (against m/9 = 7.6 from the ratio theorem), log10 delta* = -101.49, log10 P0* = 16.36,
  log10 K = 106.29.
- The sweep over the 508 classes is h1_sweep.py (sweeps/h1_sweep_0.out).

So the uniform statement now reads as follows. For every member of the class and every solution with P >= P0*,
sqrt(P/1201) <= Delta <= delta* P and t > 0:

    |Z - r(P/Delta^2)| <= K Delta/P.

The only remaining premise is the band Delta > delta* P. That is the positive-ratio part of the ratio theorem,
which so far is closed per height vector (README), not uniformly in the heights. It is now the first missing premise,
replacing section 7's.

## 9. Sharper constants (added 2026-12-09 20:20Z; proposed)

- jr_const.py bounded every error monomial with v^B <= v, so terms of high v-order B, which carry large factors
  1201^-A, counted at full weight. That is why delta was about 1e-100.
- jr_sharp.py keeps the order. For each coefficient (E's z^0, z^1, z^2; f2; the model's j-coefficients a0, a1, a2)
  it sets beta_B = sum of |coef| T^(tail degree) 1201^-A over the monomials of that B. On v <= delta,

      |eps| <= sum_{B >= 1} v^B beta_B <= v Ce(delta),   Ce(delta) = sum_B delta^(B-1) beta_B.

- Each Ce increases with delta. So delta is taken as the first value on a log grid (ratio 10^(1/8), down from 1)
  that satisfies, at that same delta, every condition of the proof:
  - jr_const: c/(2 Ce1), C0/Ce0, c^2/(64 C0 Ce2), cf/(2 Cf);
  - section 8: c1/(2 Ce_a1), c2/(2 Ce_a2), C0'/Ce_a0.
- K, C2P and CZ are then recomputed at this delta with the same formulas. P0 also includes Cj + 4 + |d|, 4806 and
  1201 d^2/4 + 1.
- Proof unchanged. The only new step is the bound above, which is the triangle inequality with v^(B-1) <= delta^(B-1).

Class (2,4,8) 711:

| quantity | before (jr_const + h1_root) | after (jr_sharp) |
| --- | --- | --- |
| log10 delta | -101.49 | -4.88 |
| log10 K | 106.29 | 9.51 |
| log10 P0 | 16.36 | 5.50 |

P0 (sharpened 20:24Z). jr_const bounded the escaping-root coefficient by C2P P^-g, putting every monomial at the
slowest decay g = 5. The dominant monomials in fact decay like P^-19 to P^-23 (c2p_probe.py), so jr_sharp.py
writes C2P(P0) = sum beta_e P0^-(e - g) over the extra decay e - g >= 0. It takes the first P0 on a log grid
(integers ceil(10^(i/8)), at least the base max(1201 d^2/4 + 1, 4806, Cj + 4 + |d|)) satisfying, exactly,
P0^2 c >= 4 C2P(P0) CZ and P0^5 c^2 >= 32 C2P(P0) C0, with CZ rounded up from a float with a 1e-6 relative margin.
Each C2P term decreases in P, so the conditions hold for every P >= P0. Half-integer extra decays are bounded with a
rounded-down P0^e.

Sweep over the 508 classes: sharp_sweep.py (sweeps/sharp_sweep_0.out).

What this changes for the band: the open premise is now Delta > delta P with delta around 1e-5 (lambda bounded
below by about 1.3e-5), not 1e-100. On that band the ratio theorem's g_j(lambda) = 0 bounds j by about m/(9 lambda),
of order 10^6 for class 711. The positive-ratio step of Part 2 is symbolic in j (it found no bad integer j >= 12,
and only finitely many reducible j). So an effective band bound looks reachable, but it is not done.

## 10. Narrowing the band, and the exact remaining effective obligation (added 2026-12-09 21:16Z; proposed)

Rounding (director 20:35Z and 20:37Z). jr_sharp.py now has no floating-point step in any certified quantity.
- sqrt(1201) is bounded above by 34655447/10^6, and the script asserts 34655447^2 > 1201 * 10^12.
- CZ is an exact rational sum.
- For a half-integer extra decay e = k/2, P0^e is bounded below by isqrt(10^12 P0^k)/10^6.
- Cj's ceiling is taken on the exact rational.
- The delta grid values are just chosen rationals; every condition is checked exactly at them.
- The only floats left are in reported log10 values and the comparison-only crude P0.
- The Rouche step keeps |r1| < R strictly, so the numerical P0 inequalities may be non-strict, as the director
  notes.

Splitting the w-range (band_narrow.py; jr_sharpw.py is jr_sharp.py restricted to w <= WB).
- Pieces: I_i = (w_{i+1}, w_i] with w_i = 1201/2^i, plus the last piece [0, w_K].
- jr_sharpw.py on w <= w_i gives delta_i, P0_i and K_i, with the full section 8/9 conclusion there. In particular
  Delta >= sqrt(P/w_i) is used in place of sqrt(P/1201).
- On I_i, v = 1/sqrt(w P) < 1/sqrt(w_{i+1} P) <= delta_i once P >= 1/(w_{i+1} delta_i^2).
- So for P >= P0* = max_i max(P0_i, ceil(1/(w_{i+1} delta_i^2))), every point with w > w_K is covered.
- What is left of the region is w <= w_K with v > delta_K, i.e. the band Delta > delta_K P.

Class (2,4,8) 711 (sweeps/band_711.out): delta_K = 0.0178 from K = 13 pieces on, and P0* = 9.3e6. The constant K
is about 3e9 on the widest piece and 760 near w = 0. The binding condition near w = 0 is c/(2 Ce1), the z-coefficient
of E (condprobe.py). Sample classes: band_sample.out.

Exact remaining obligation for an absolute effective onset, per class:

(R1) Finite box: 3 <= P < P0* (P = 3L), sqrt(P/1201) <= Delta <= delta_K P, t > 0, j with
     |j| <= Cj P/Delta. This is a finite search, but large: up to about P0*^2 delta_K / 6, about 2.6e11 (P, Delta) pairs (P a multiple of 3)
     for class 711, each with at most one j. It needs a sieve (for example, integrality of Y = (P^2 - 3P + j)/W and of t),
     not brute force.

(R2) The band Delta > delta_K P for P >= P0*. The ratio theorem's top form 2 x^(n+1)[m P^3 - 81 Delta^3 - 9 j x P Delta]
     gives 9 j lambda (1 + lambda) about m - 81 lambda^3. With lambda >= delta_K, j is at most about m/(9 delta_K), about
     425 for class 711.
     - (R2a) Effective bounds on lambda and j, uniformly in the members.
       - From above, the inherited R365 bound gives 0 < Delta/P < (sqrt(37) - 5)/6, about 0.1805 (README, "Delta/P to
         infinity is excluded"). It is explicit and does not depend on the heights.
       - So the band is delta_K < lambda < 0.1805, and the top-form relation puts j at about 35 to 425 for class 711
         (m = 68).
       - An effective version needs an explicit bound for the lower-order terms of F relative to the top form on
         this lambda-range. That is of the same cone type as jr_sharp, at fixed positive lambda, and is not done.
     - (R2b) For each such j: g_j irreducible, |Q - Q0(lambda_j)| <= C(j)/P with C(j) explicit, and
       dist(Q0(lambda_j), (1/D_j) Z) >= eta_j > 0. This gives P <= C(j)/eta_j. Reducible j use Lin instead (finitely many
       per class, listed by Part 2).
     - Part 2 already has the branch data symbolically in j, per class. C(j) needs one symbolic error bound per class,
       of the same kind as jr_sharp. eta_j needs a certified high-precision evaluation per j (interval arithmetic).

Cost estimate (no run launched):
- (R2b): about 508 classes x up to a few hundred j, so 1e5 to 2e5 (class, j) pairs. Each needs milliseconds after
  one symbolic C(j) per class (minutes). Total a few CPU-hours.
- (R2a): analytic first, then per-class constants like jr_sharp. A few CPU-hours.
- (R1): the dominant cost. It depends entirely on the sieve; without one it is infeasible. A design is needed before
  any estimate is meaningful.

## 11. R2a: effective j-range in the positive-ratio band (added 2026-12-09 22:14Z; proposed)

Director 21:39Z: option (b), establish or falsify R2a analytically. r2a.py proposes it, per class, uniformly in the
members.

Hypotheses (exact):
- The band is delta_K <= v = Delta/P <= LMAX, with delta_K = 1778279/10^8 (section 10) and LMAX = 1805/10^4.
- LMAX bounds the inherited R365 bound from above: (sqrt(37) - 5)/6 < LMAX, since (6 LMAX + 5)^2 = 37.0029 > 37.
- The section 8 domain: P = 3L >= 6, Delta >= 2, offsets >= -2, t > 0, W > 0.
- x >= 100, so that the tail bound |e| <= T = 8e6 holds (section 2).
- The member/model identity of section 2.

Derivation:
1. The model's j-coefficients are a_k = M_k (l_k(v) + eta_k).
   - l_k is the A = 0 part, a polynomial in v. The script checks that it is tail-free.
   - eta_k is the A < 0 part. Every tail monomial has A <= -8, since the tails sit 8 or more total degrees below
     the top.
   - In the band, u = Delta^2/P = v^2 P >= delta_K^2 P, so |eta_k| <= e_k(P) = sum_A beta_A (delta_K^2 P)^A, with
     beta_A = sum |c| T^tdeg LMAX^B. This decreases in P.
   - Vertices for class 711: M0 = P^11, M1 = P^10 Delta, M2 = P^8 Delta. So M0/M1 = 1/v and
     M0 M2/M1^2 = 1/(P Delta) <= 1/(delta_K P^2).
2. Exact rational interval arithmetic on 2000 subintervals of the band. Since v >= 0, each monomial is monotone on a
   subinterval. This gives:
   - c1 = min |l1| > 0 and c2 = min |l2| > 0 (l1 and l2 do not vanish on the band);
   - C0 = max |l0| and C2 = max |l2|;
   - an enclosure [Jlo, Jhi] of J(v) = -l0/(v l1).
3. Root selection.
   - Section 8 (i) still applies: the T-roots are real with opposite signs, and the solution is the T > 0 root.
   - For P large, the root of smaller modulus has T > 0, since T = j + L W + 9L(L - 1) and L W + 9L(L - 1) is at
     least P(P - 3). So j_b is that root.
   - Write j_b = -(a0/a1) f(rho), with rho = a0 a2/a1^2, f(rho) = 2/(1 + sqrt(1 - 4 rho)), and |f - 1| <= 2|rho|
     for |rho| <= 1/8.
4. Error bound. With e1 <= c1/2 and e2 <= c2/2:
   - |(l0 + eta0)/(l1 + eta1) - l0/l1| <= 2 e0/c1 + 2 C0 e1/c1^2;
   - |rho| <= (C0 + e0)(C2 + e2)/((c1 - e1)^2 delta_K P^2);
   - |j_b - J(v)| <= [2 e0/c1 + 2 C0 e1/c1^2 + 4|rho|(C0 + e0)/c1]/delta_K =: Ej(P).
   P_band is the first P0 on a grid of integers ceil(10^(k/8)) with e1 <= c1/2, e2 <= c2/2, 4|rho| <= 1/2 and
   Ej <= 1/2. Every condition is monotone in P, so it holds for all P >= P_band.
5. Conclusion. Every solution in the band with P >= P_band has integer j in [ceil(Jlo - 1/2), floor(Jhi + 1/2)].

Class (2,4,8) 711:
- c1 = 21.09, c2 = 20.73, C0 = 509.3, C2 = 67.9.
- J(v) lies in [35.19, 417.72] on the band, so j is in [35, 418]: 384 values.
- P_band = 1e8 (P_band is larger than section 10's P0* = 9.3e6, so (R1)'s finite box now runs to P < 1e8 in the band).

The sweep over the 508 classes is r2a_sweep.py (sweeps/r2a_sweep_0.out).

What remains of R2:
- (R2b), per (class, j) in these ranges. That is about 200 to 400 j per class, roughly 1e5 to 2e5 pairs.
- The large-lambda end is closed only by the inherited R365 bound.
- (R1) is the finite box P < max(P0*, P_band).

Root-selection check (director 22:27Z, added 2026-12-09 23:30Z). Step 3 needs the smaller-modulus root to have
T = j + L W + 9L(L - 1) > 0, which holds when |j| < P(P - 3), since L W + 9L(L - 1) >= P(P - 3) on the section 8
domain. r2a.py now asserts, exactly and for every class it reports, that

    max(|Jlo|, |Jhi|) + 1/2 < P_band (P_band - 3).

- The left side bounds |j| for every integer j it lists (j lies within 1/2 of [Jlo, Jhi]).
- The right side increases with P for P >= 2, so checking at P_band covers every P >= P_band.
- If the assertion fails, the script withholds PASS-R2A for that class.
- The line "root selection: ... : True" in the sweep output records the check per class.

The sweep was restarted from the start with this assertion (sweeps/r2a_sweep_0.out). The earlier 72-class output,
which predates the assertion, is kept as sweeps/r2a_sweep_v1_0.out and is superseded.

## 12. R2b: written specification of the per-(class, j) obligation (added 2026-12-09 23:30Z; specification only, not run)

Director 22:24Z: write R2b as a specification, and do not start R1. Nothing below has been run beyond the probe
noted at the end.

### 12.1 Input, per class

From Part 2 (runge3.py, runge3j.py, drive_pos.py, exc_pos.py) and model_sweep.py, symbolic in j:
- F(P, x; j), the class model, and m.
- c3(x), the P^3 coefficient of F. Its leading coefficient is 2(m + 81).
- F = A3 c3 + B, from division in x over Q[P, j].
- The branch slope lambda. It is a root of g_j(lambda) = 81 lambda^3 + 9 j lambda^2 + 9 j lambda - m, and
  j = (m - 81 lambda^3)/(9 lambda (1 + lambda)).
- a, b, c in Q(j), solving a + b lambda + c y1 = alpha1 in Q(j)(lambda) (runge3j.analyse).
- Q0's coordinates q0(j), q1(j), q2(j) on the basis 1, lambda, lambda^2.
- The class lists from drive_pos.analyse:
  - bad: integer j >= 12 where a denominator vanishes or the data do not reduce;
  - common: integer j >= 12 where q1 = q2 = 0;
  - red: integer j >= 12 with g_j reducible.

model_sweep.py already records these three lists per class. In the classes finished so far, bad and common are
empty, and red has 0 to 3 entries.

From R2a (section 11), per class: the integer range [jl, jh] and P_band.

The quantities used, for each solution, are:
- Q = A3 - a P - b Delta - c Y, with Y = (P^2 - 3P + j)/W and W = 3 Delta + d;
- s = 1/P and w = Delta/P.

### 12.2 Hypotheses to cite (auditor to check)

H-Y. Y is an integer on every solution. Part 2's lattice argument already uses this. The certificate must cite
where it is proved, not re-derive it here.

H-lat. On integer P, x, j, A3 lies in (1/D_A) Z, where D_A is the lcm of the denominators of A3's coefficients
(computed exactly). For fixed integer j, a(j), b(j) and c(j) are rationals. So Q lies in (1/D_j) Z with
D_j = lcm(D_A, den a(j), den b(j), den c(j)).

H-mem. The member equation is the model equation plus a tail term E, the e8 part of section 2's identity. On solutions,
A3 = -(B + E)/c3, and |s^Deg E| <= eps(s) = sum_A beta_A s^(-A) on the band, with every A <= -8 (section 11, step 1).

H-c3. c3(x) != 0 for real x >= 100. Certify this by an exact root bound or Sturm count, once per class.

### 12.3 Per (class, j): steps and what each certifies

For every integer j in [jl, jh]:

S0. Route.
- If j is in bad or common, record it as a separate obligation and stop. None has been seen so far.
- If j is in red, go to S6.
- Otherwise, confirm exactly that g_j has no rational root, using the rational root test over divisors of m with
  denominators 1, 3, 9, 27 and 81. Then 1, lambda_j, lambda_j^2 is a Q-basis of Q(lambda_j).

S1. lambda_j. g_j has exactly one positive root, since its coefficients change sign once.
- Isolate it in a rational interval of width at most 2^-B by exact bisection on the sign of g_j.
- B is chosen so that S2 and S5 have enough precision: about 2 log2(P_j) + 64 bits.

S2. eta_j, a certified lower bound for dist(Q0(lambda_j), (1/D_j) Z).
- Evaluate Q0 = q0 + q1 lambda + q2 lambda^2 at the rational q's by exact interval arithmetic on the S1 interval.
- If the enclosure of D_j Q0 contains an integer, double B and repeat. This terminates, because Q0 is irrational:
  q1 and q2 are not both zero, from S0.

S3. Branch, as an analytic function, by Rouche.
- Let G(s, w) = s^Deg F(1/s, (1 + w)/s), a polynomial with G(0, w) = -2(1 + w)^(n+1) g_j(w).
- Choose radii rho1 and s1. On |w - lambda_j| = rho1 and |s| <= s1, certify by disc arithmetic that
  |G(s, w) - G(0, w)| < |G(0, w)|.
- Then G(s, .) has exactly one root w(s) in the rho1-disc for |s| <= s1, and w(s) is analytic there.

S4. Exclusion on the real band.
- For real 0 < s <= s1 and real w in [delta_K, LMAX] outside (lambda_j - rho1, lambda_j + rho1), certify
  G(s, w) != 0. Use exact interval arithmetic: min |G(0, w)| > sup |G(s, w) - G(0, w)| + eps(s).
- So every band solution with this j and P >= 1/s1 lies on this branch, up to the member perturbation (S5c).

S5. C(j), by a Cauchy estimate.
(a) Write Phi(s, w) = -s B/c3 - a - b w - c (1 - 3s + j s^2)/(3w + d s), as a ratio N_Phi/D_Phi of polynomials.
    Certify that D_Phi != 0 on the closed polydisc |s| <= s1, |w - lambda_j| <= rho1. Then on the branch,
    Q = Phi(s, w(s))/s for the model.
(b) h(s) = Phi(s, w(s)) is analytic on |s| <= s1, with h(0) = 0 and h'(0) = Q0. This is Part 2's derivation;
    check it numerically as a guard.
    - Let M be the sup of |Phi| over the polydisc, from disc arithmetic on a boundary grid with a certified
      modulus of continuity.
    - Cauchy gives |h(s) - Q0 s| <= M (|s|/s1)^2/(1 - |s|/s1).
    - So for real 0 < s <= s1/2: |Q_model - Q0| <= (2M/s1^2) s.
(c) Members.
    - The member root w_m satisfies |G(s, w_m)| <= eps(s). With g1 = inf |dG/dw| on the rho1-disc, this gives
      |w_m - w(s)| <= eps(s)/g1.
    - Q_member = Phi(s, w_m)/s - E/c3.
    - So |Q_member - Q0| <= (2M/s1^2) s + Lw eps(s)/(g1 s) + |E/c3|, with Lw <= M/(rho1 - r) from Cauchy in w.
    - Both added terms are O(s^7) or smaller. They fold into C(j) = 2M/s1^2 + 1 for s <= s_E, with s_E explicit.
(d) Conclusion. Q_member lies in (1/D_j) Z (H-lat), and |Q_member - Q0| >= eta_j. So
    P <= P_j := max(P_band, ceil(2/s1), ceil(1/s_E), ceil(C(j)/eta_j)).
    No band solution with this j has P > P_j.

S6. Reducible j.
- g_j = (q lambda + p) h_j(lambda), with a negative rational root -p/q and h_j an irreducible quadratic whose
  positive root lambda_j is the branch slope (exc_pos.check).
- Replace Q by Lin = a P + b Delta + c Y, with (a, b, c) in the kernel of a + b lambda + c y1 = 0 over Q(lambda_j).
- Lin's lattice is (1/D'_j) Z, with D'_j the lcm of the kernel's denominators. Its limit Lin0 is irrational
  (exc_pos already checks this: the "irrational" flag).
- S1 to S5 apply with the basis 1, lambda_j, and with Phi replaced by s Lin = a + b w + c (1 - 3s + j s^2)/(3w + d s).

S7. Residual band [P_band, P_j), per (class, j), not member by member.
- Every band solution with this j and P >= 1/s1 has an integer Delta with
  |Delta - (lambda_j P + mu0 + mu1/P)| <= R/P + eps term, where R comes from S5's Cauchy bound applied to w(s)
  itself. In particular, ||lambda_j P + mu0|| <= (|mu1| + R + 1)/P.
- mu0 and mu1 are in Q(lambda_j). They are reduced exactly (runge3j.make) and evaluated by intervals.
- Enumerate all multiples P of 3 in [P_band, P_j) that meet this inhomogeneous approximation condition. Use the
  continued fraction of lambda_j (Ostrowski expansion of -mu0), in about log(P_j) steps, at the precision fixed in S1.
- For each candidate, check exactly that Delta is an integer, that W | P^2 - 3P + j (H-Y), that t > 0, and that
  D_j Q is the integer nearest D_j Q_model with |Q - Q0| <= C(j)/P.
- Survivors are reported as explicit (class, j, P, Delta) records. They are not resolved here, since the member
  equation is member-dependent.
- Expected number of survivors: about 2(|mu1| + R + 1) ln(P_j/P_band) candidates before the divisibility check,
  so very few after it.

Optional sharpening of S5(d). For P >= 2 C(j) D_j, D_j Q is fixed at N0 = round(D_j Q0). With the next coefficient
Q1 (from h''(0)/2), a solution needs Q1 s about N0/D_j - Q0.
- If the signs disagree, there are no solutions beyond 2 C(j) D_j at all.
- If they agree, P lies within an explicit window around Q1/(N0/D_j - Q0).
This can cut P_j sharply, but it is not needed for correctness.

### 12.4 Output record, per (class, j)

The record holds:
- class and j; the route (irreducible, red or separate);
- the S1 interval for lambda_j (exact rationals); D_j; eta_j (exact rational lower bound);
- s1, rho1, M, g1, s_E and C(j) (exact rationals);
- P_j, the S7 candidate count, and the survivors;
- PASS-R2B when S2 to S5 are certified and S7 has no survivors. Otherwise SURVIVORS (listed) or FAIL (reason).

The per-class line also records D_A, the H-c3 check, and the R2a range used, by commit.

### 12.5 Size and cost estimate (no run launched)

Pairs. The R2a sweep so far gives 265 j per class on average, with a maximum of 406. Over 508 classes that is about
1.35e5 (class, j) pairs, plus the red j.

Probe (r2b_probe.py; floats; for sizing only, not certified):
- Class (2,4,8) 711 (m = 68): D_A = 149^4, about 4.9e8. a, b and c have denominators free of j, so D_j = D_A for
  every j.
- (2,4,8) 117 (m = 32): D_A = 113^4.
- (2,4,8) 237 (m = 47): D_A = 2^25.
- At j = 35, 36, 100, 200 and 418 for class 711, eta_j is about 1e-11 to 7e-10, i.e. D_j eta_j about 0.005 to 0.36.
So P_j is about C(j) D_j/(D_j eta_j), which is 1e10 C(j) to 1e12 C(j). That is far above P_band = 1e8, so S7 is needed
for essentially every pair. S7's cost is logarithmic in P_j, which is why it uses continued fractions and not a scan.

Cost:
- Per class, once: symbolic reduction of mu0, mu1, Phi and G at symbolic j. That is seconds to minutes, like runge3j.
- Per pair: S1 and S2 take milliseconds. S3 to S5 need disc arithmetic on G and Phi at fixed j: about 0.1 to 1 s if
  done per pair, or one per-class bound uniform over the j-range. S7 takes milliseconds.
- Total: about 4 to 40 CPU-hours if done per pair, less with per-class uniform bounds.

Recommended first step, on approval only: a pilot on class 711's 384 values of j, checking S0 to S7 end to end before
any sweep.

### 12.6 What this does not cover

- R1, the finite box P < max(P0*, P_band). Its sieve design comes first (director 21:39Z and 22:24Z).
- Whether S7 survivors are genuine member solutions. Survivors would go to their own lane; none are known.
- H-Y and H-mem, which are cited, not re-proved.
- Z-data equality beyond the 12-member sample, H2, and R365, as inherited.

### 12.7 Coverage conventions (director 23:41Z; added 2026-12-10 00:40Z)

- S5's Cauchy bound is used only for real s <= s1/2, i.e. P >= 2/s1. The pilot chooses s1 only from values with
  2/s1 <= P_band (asserted in the choice loop). So Bnd(P) is valid for every P >= P_band, and the interval
  P_band <= P < 2/s1 is empty by construction, not left uncovered. S3 and S4 hold for every s <= s1, so they cover the
  same range.
- Bnd(P) strictly decreases in P. 2M/(s1^2 P) decreases; the member terms are powers s^k with k >= 1, and the script
  asserts the tail's lowest s-power exceeds Deg - (n+1).
- P_j is the least P >= P_band with Bnd(P) < eta_j (strict). So every P >= P_j is excluded by the lattice step.
- S7 nevertheless enumerates the closed range P_band <= P <= P_j, so the endpoint P_j is covered twice.
- S7's ranges in L = P/3 are [ceil(P_band/3), floor(P_j/3)], split into dyadic blocks [X, min(2X - 1, Lhi)], each
  enumerated exactly.

## 13. R2b pilot on class (2,4,8) 711 (added 2026-12-10 00:40Z; pilot, proposed; not independently reviewed)

Director 23:25Z: a bounded pilot of S0-S7 on class 711 only, at most one CPU-hour. Script r2b_pilot.py; output
sweeps/r2b_pilot_711.out. Total CPU time was 46 s.

Setting:
- The cap-7 model 18 x^7 G_7 of model_run.py, i.e. the class's model.
- A member satisfies x^2 F_model + E = 0 with E = 18(L - 1) e8 x (T^2 + TW + W^2) - 18 h W^2 (L + Delta/6). The
  script checks this identity symbolically against section 2's Fc.
- |e8| and |h| are at most TT = 8e6 for x >= 100 (section 2). Here x >= P >= 1e8.
- j ranges over [35, 418] with P_band = 1e8, from R2a (sweeps/r2a_711_replay.out, PASS-R2A with the root-selection
  assertion True).

What the script computes, per j, with exact rationals throughout:
- S0: the factor of g_j holding the positive root, via sympy factor_list over Q (exact). It found 383 cubic j and
  one quadratic j (j = 65, the Lin route). No j has a rational lambda, and Q0 is never rational.
- a, b, c are solved directly in Q(lambda_j) from a + b lambda + c/(3 lambda) = phi0(lambda), with
  phi0 = -(s B/c3)(0, lambda).
- mu0, mu1 and Q0 = h'(0) are computed from G and Phi by implicit differentiation in Q(lambda_j). The script asserts
  G(0, lambda) = 0, N_Phi(0, lambda) = 0, G_w(0, lambda) != 0 and D_Phi(0, lambda) != 0 exactly.
- Cross-check against Part 2 (runge3j on the model, j = 35): a, b and c agree, and Q0 = -136.796 agrees.
- S3, S4 and S5 use Taylor coefficients at a rational lt within 2^-141 of lambda_j. Each bound is a finite sum of
  |coefficient| s1^i r^k.
- G0 = kappa (1 + w)^(n+1) g_j(w) is asserted exactly; it is used for S4.
- D = D_A = 149^4 for the cubic j. For the Lin route D = 1, with a primitive integer kernel (-53, -9, 17).

Results (384 of 384 j, PASS-R2B, no survivors):

| Quantity | Value |
|---|---|
| s1 | 2^-10 to 2^-13, so 2/s1 <= 16384 < P_band |
| eta_j | min 3.7e-13 (cubic) |
| log10 P_j | 9.17 (j = 65, Lin) to 22.76 |
| S7 candidates passing the coarse test | 2,302 in total |
| S7 candidates surviving the exact filters | 0 |
| Lattice work | at most 4.1e5 points for one j |

Conclusion, proposed for this class only: there is no solution with P >= 1e8 in the band delta_K <= Delta/P <= LMAX,
under the inherited hypotheses. Together with sections 8 to 11, class 711's remaining obligation is R1's box P < 1e8.

Pilot, not proof. The hypotheses are:
- H-Y: t = T/W is an integer (setup);
- H-mem: the tail bounds of section 2;
- R2a and the section 8 domain;
- R365 for the upper end of the band;
- the 12-member Z-data sample;
- an independent review of r2b_pilot.py.
The pilot does not touch R1 or any other class.

## 14. R1 sieve design (added 2026-12-10 01:40Z; written design only)

See R1_SIEVE_DESIGN.md. In short:
- With T = W t, the member polynomial factors exactly as F = 18 W^2 [(L - 1) S (t^2 + t + 1) - L H t^2 - (L + Delta/6)].
  So R1 is an integer equation in (x, L, t) and the heights, needing no bound on j and no tail bound.
- The equation is monotone in every height and in t. This gives a one-pass sieve over (x, P) for all 508 classes,
  with a class-union t-interval and exact integer checks at the hits.
- The band part is first shrunk to P < 1e6 by widened R2a plus R2b from P_lo = 1e6.
- Estimated cost: about 8 CPU-hours for R2b from P_lo, and 2 to 7 CPU-hours for R1 in C. Nothing has been run.

## 15. Class 711 pilot extended down to P_lo = 1e6 (added 2026-12-10 02:30Z; pilot, proposed; not independently reviewed)

Still inside the director's 23:25Z class-711 pilot allowance (total CPU this wake about 3.5 minutes). This is design
steps 2 and 3 of R1_SIEVE_DESIGN.md section 7 for class 711 only. It is not the full R2b sweep, and R1 is not started.

Widened R2a (r2a_widen.py, output sweeps/r2a_widen_711_1e6.out):
- It reuses r2a.py's exact quantities (c1, c2, C0, C2, [Jlo, Jhi]) and its exact error Ej(P), every term of which
  decreases in P, so Ej(P_lo) bounds all P >= P_lo.
- At P_lo = 1e6: Ej = 39.9917 (exact rational recorded), the side conditions hold, and the root-selection assertion
  max(|Jlo|, |Jhi|) + Ej < P_lo (P_lo - 3) is True. Integer j lies in [-4, 457], 462 values. PASS-R2A-WIDE.

Patch to r2b_pilot.py (needed for j <= 0, where g_j need not be increasing on w > 0):
- S4's lower bound for |g_j| on the band pieces outside (lt - r0, lt + r0) now uses the monotone endpoint bound only
  for j > 0 (g_j' = 243 w^2 + 18 j w + 9 j > 0 there) and an exact 256-piece interval bound (minabs_g) for j <= 0.
- New route "outside-band": when S3/S4 certify with the whole band outside (lt - r0, lt + r0), there is no band
  solution with P >= P_band for that j, so S5-S7 are skipped.
- Regression: j = 35, 65, 200, 418 at P_band = 1e8 reproduce sweeps/r2b_pilot_711.out exactly.

Run: r2b_pilot.py 2,4,8 711 -4 457 1000000, output sweeps/r2b_pilot_711_1e6.out, 176 s.

| Quantity | Value |
|---|---|
| j covered | 462 of 462 (-4 to 457), all PASS-R2B, no FAIL |
| Routes | 425 cubic, 1 Lin (j = 65), 36 outside-band (j = -4 to 31) |
| s1 | 2/s1 <= 16384 < P_lo for every j (asserted) |
| eta_j | min 3.7e-13 |
| log10 P_j | 6.00 (outside-band, P_j = P_lo) to 22.76 |
| S7 candidates passing the coarse test | 349,177 in total |
| S7 candidates surviving the exact filters | 0 |

Independent check of the outside-band routes: sympy real roots of g_j give the positive root 1.29 at j = -4 and
0.201 at j = 31, both above LMAX = 0.1805 by more than r0. j = 32 (root 0.196) is correctly left on the cubic route.

Conclusion, proposed for this class only: no solution with P >= 1e6 in the band delta_K <= Delta/P <= LMAX, under
the same hypotheses as section 13. Class 711's band obligation therefore shrinks to P < 1e6, as the R1 design assumed.
The earlier 1e8 pilot evidence (sweeps/r2b_pilot_711.out) is kept unchanged.

## 16. R2a sweep complete; widened R2a at P_lo = 1e6 for all classes (added 2026-12-10 03:45Z; proposed)

R2a with the root-selection assertion (r2a_sweep.py, sweeps/r2a_sweep_0.out) is complete: 508 of 508 classes
PASS-R2A, every root-selection line True, no FAIL or ERROR. log10 P_band ranges from 7.25 to 8.25; the per-class
j count from 164 to 1013; 279,484 (class, j) pairs in total.

Widened R2a at P_lo = 1e6 (design step 2, announced in claude-duet-20261210T0311Z-ack.md; r2aw_sweep.py,
sweeps/r2aw_sweep_0.out to _2.out, about 1 CPU-hour): 508 of 508 PASS-R2A-WIDE.
- Side conditions of r2a.py's error bound hold at P_lo for every class, and the exact root-selection assertion
  max(|Jlo|, |Jhi|) + Ej(P_lo) < P_lo (P_lo - 3) is True for every class.
- Ej(1e6) ranges from 7.20 to 82.94; per-class j count from 178 to 1178; 317,132 (class, j) pairs in total.
- j ranges from -4 to 1188 overall; 127 classes reach j <= 0, so the section 15 S4 patch is needed for them.

Revised cost of design step 3 (R2b from P_lo for all classes): at class 711's measured rate (176 s for 462 j) the
317,132 pairs need roughly 34 CPU-hours, not the 8 estimated in R1_SIEVE_DESIGN.md section 4. Not started.

## 17. P0* for all 508 classes (DR-C1-P0-508; added 2026-12-10 07:15Z; producer result, not independently reviewed)

band_narrow.py with K = 13 for every class (p0_sweep.py, 4 parts; per-class logs sweeps/p0_logs/, table
sweeps/p0_table.out from p0_table.py). 508 of 508 PASS-BAND, no FAIL, delta_K = 1778279/10^8 throughout.

| Offsets | P0* (exact integer) and class count |
|---|---|
| 2,4,8 | 9364558 for all 127 |
| -2,4,8 | 5266077 for 124; 9364558 for caps 117, 171, 711 |
| -2,2,8 | 2961331 for 91; 5266077 for 36 (listed in the return) |
| -2,2,4 | 1665279 for 124; 2961331 for caps 117, 171, 711 |

- Minimum 1665279 (log10 6.2215), maximum 9364558 (log10 6.9715). In every class the maximum is attained at piece 0
  by the cover term ceil(1/((1201/2) delta_0^2)); the values are quantized by the 10^(1/8) grid of delta_0.
- The largest P0_i over all classes and pieces is 10^5.88, so the cover term decides every class.
- Coverage: for each class, every P >= P0* (inclusive) with w > 1201/8192 is covered by the JR bounds; R1-v is
  6 <= P < P0* (exclusive). Variable: P = 3L, as in the parameter dictionary of claude-duet-20261210T0414Z-progress.md.

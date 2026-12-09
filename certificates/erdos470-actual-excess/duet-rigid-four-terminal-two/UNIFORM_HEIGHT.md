# Zero ratio, terminal exponent two: towards a uniform-in-height argument

Status: Lemma A proved by hand; Lemmas B and C are read-window computations on sample vectors; a survey. Not a proof
for all heights.

## Setting

F = 18 H G with H = prod (x+c)^a, sigma = S/H = prod_i (1 + y_i + ... + y_i^(a_i)), y_i = 1/(x+c_i), and

    G = (L-1) sigma (T^2 + T W + W^2) - L T^2 - W^2 (L + Delta/6) / H,   T = P(x + d/3 - 3) + j.

F has degree 3 in P. c3 = [P^3] F = 18 H g3 with g3 = [P^3] G. Write sigma = 1 + sum_k s_k x^-k (u = 1/x).
s_k depends only on the offsets and on min(a_i, k). N = sum a_i, so 1/H = x^-N (1 + O(u)).

## Lemma A (A3 depends only on heights capped at 6), proved by hand

A3 is the quotient of F by c3 in x. For polynomials this is the polynomial part of the Laurent expansion of
F/c3 = G/g3 at x = infinity; H cancels.

1. s_1 = 3 and s_2 = 3 + sum(I1 - c) = k = 9 - d for every vector. With these, the u^-1 and u^0 coefficients of g3
   vanish identically and g3 = ((m+81)/9) u + O(u^2). This matches deg c3 = n + 1 and LC(c3) = 2(m+81), asserted at
   every vector in runge3.py.
2. G has its top term at u^-2, and s_k enters G at u^(k-2) and g3 at u^(k-2). The 1/H term enters G at u^(N-3)
   and g3 at u^N.
3. The u^0 coefficient of G/g3 reads G at orders u^-2..u^1 and g3 at orders u^1..u^4. A3 (orders u^-3..u^0) therefore
   reads s_k only for k <= 6, and reads the 1/H term only when N - 3 <= 1 or N <= 4, that is, only when N <= 4.

So for every vector with N >= 5, A3 is a fixed polynomial in P, x, j whose coefficients depend only on d and
s_1..s_6, that is, only on the offsets and min(a_i, 6). (Every vector outside the 256 already covered has some
a_i >= 5, so N >= 7.)

Machine check of the read window (a3sym2.py): with s_1..s_3 exact and s_4..s_10 replaced by free symbols e4..e10,
and the 1/H term by h x^-Nh, A3 contains exactly e4, e5, e6 and no h for Nh = 5. It contains h for Nh = 4.
Checked at (2,4,8)(7,1,1), (-2,2,4)(3,2,1) and (-2,4,8)(3,3,3).

The negative part B/c3 = sum_{e<0} phi_e(P, j) x^e has phi_e of P-degree 2 and j-degree 2 for e = -1..-6.
phi_-1 already reads e7, and reads h when N = 5 (same script, last column).

## Lemma B (positive-ratio branch reads heights capped at 7), read window

The positive-ratio data a, b, c and the kappas come from runge3.py: the branch P = 1/w, Delta = lam P + mu0 + mu1 w + ...,
j = j(lam) of F = 0, the expansion of B/c3 on it, and Y. Two facts:

1. On F = 0 we have G = 0, so B/c3 = G/g3 - A3 = -A3 exactly. The quantities alpha1 and alpha0 are therefore read
   from A3 (Lemma A, heights capped at 6) and the branch, not from the s_7 term of phi_-1 seen above. This explains
   the failed naive window.
2. Branch window (branchsym.py, exact, fixed lam = 7/5): with w^5 G expanded on the branch, mu0 first enters at w^4,
   s_k enters at w^k, and the 1/H term enters at w^(N+2). So mu_i reads s_k only for k <= 4 + i, and the 1/H term only
   when N + 2 <= 4 + i. runge3.py uses mu_0..mu_3, which read s_4..s_7 and see 1/H only when N <= 5. Checked with
   free tail symbols at (2,4,8)(7,1,1) and (-2,2,8)(3,3,3): mu_i contains exactly e4..e_(4+i). With all tails
   exact, the values agree with runge3.py's mu_0..mu_2.

So for N >= 6 the data a, b, c and kappa0..kappa2 depend only on the offsets and min(a_i, 7).

## Lemma C (the z = kappa0 branch reads heights capped at 7)

On F = 0, the second equation F2 is c3 W (Z - kappa0), so the branch is cut out by F and
Zfun = W(A3 - aP - b Delta - kappa2 j^2 - kappa1 j - kappa0) - c(P^2 - 3P + j). For N >= 6, Zfun depends only on
min(a_i, 7) by Lemmas A and B.

- b23fast.py finds the Delta branch from E = Res_j(F, Zfun) with lag 0: u_i is read from E's weighted depth <= i,
  because c is a simple root of the binomial s = 2/3 edge. b23j.py finds the j branch from F with lag 0: v_i reads
  F's depth <= i, because co1 c != 0. The limit l and rho1 of R = Delta - kappa j^2 - beta j read u_0..u_3 and
  v_0..v_3. kappa and beta read less.
- e_depth.py compares E for the vector with E for the models 18 x^K G_K (sigma cut after s_K, 1/H dropped).
  Normalised by the top edge, s_k first changes E at weighted depth 3k - 19. The vector and the K = 7 model agree
  through depth 4, and first differ at depth 5, where s_8 enters. This holds at (h,1,1) = (7,1,1) for all four
  offsets and at (2,4,8)(1,1,7) (e_depth_*.out). The 1/H term behaves like s_k with 3k - 15 = 3N - 7, so it reaches
  E at depth 3N - 11 >= 5 once N >= 6.
- Hence u_0..u_4 and v_0..v_3 of the vector equal those of the K = 7 model, and so do w0, kappa, beta, l and rho1.
  This matches the survey: l and rho1 change between caps 6 and 7 (s_7 enters at depth 2), not after.
- newton_ex.py gives exact valuations of the Jacobian of (F, Zfun) on the branch: det has valuation -34 against
  -44 for its two products. The (U, V) system is nearly degenerate, so a plain Newton bound is weaker (it gives
  shifts from s_8 only at order t^5). The eliminant route above is the one used.

Per class, the depth claim (vector and model agree through depth 4) is a computation. It needs to be part of the
per-model run, together with the 1/H depth.

## The finite remainder and the per-class certificate

A class with all caps below 7 is one vector. Every vector outside the 256 already done has a height 5 or more, so
N >= 7. The remainder:

- Part 1, sweep6.py: the 608 vectors with heights <= 6 and largest height 5 or 6, run with the per-vector code.
- Part 2, model_sweep.py: the 508 classes with some cap 7 (so N >= 9). Each is run on its model 18 x^7 G_7 through
  model_run.py. That script swaps the model in for the physical polynomial and relaxes runge3's degree assertion.
  At (2,4,8) with caps (7,1,1), the model reproduces the vectors' data exactly: the stab.py digest, w0, l and rho1
  are equal to those of (7,1,1) and (8,1,1).

Certificate (model_cert.py), per class. The sigma tail after s_7 is written as a free symbol e8 times x^-8, and the
1/H term as h x^-9. A deeper tail term e_k x^-k is the e8 term times x^-(k-8), with the same shape, and so is the
1/H term at N > 9 (times x^-(N-9)). Res_j is at most quadratic in F's coefficients, because deg_j Zfun = 2. So each
contribution of a deeper term to E is an e8, e8^2, h, h^2 or e8 h contribution divided by a power of x. That lowers
its weighted degree in every direction used, so it suffices to check e8 and h:

1. in F, the tail terms lie at depth >= 4 along (3, 2, 1) (the j branch reads depth <= 3);
2. in E at z = kappa0, the tail lies at depth >= 5 along (3, 2) (Lemma C) and strictly below the model's upper hull at
   every slope 1/2 <= s <= 1 (H2);
3. the same for E with z free (check 1).

The positive-ratio branch needs no per-class check. s_k enters w^5 G at w^k (k >= 8) and 1/H at w^(N+2) >= w^11,
while runge3 reads mu_0..mu_3 at w^4..w^7 (Lemma B).

Certified so far: (2,4,8) caps (7,1,1), with depths 5 and 6 and hull margins 5/3 and 2; and (-2,2,4) caps (1,7,7)
(cert_test_177.out).

Lemma D (CERT_CLASS_248_7.md) replaces the hand argument above with an exact identity,
G_member - G_7 = x^-8 [rho(x) A - x^(8-N) (x^N/H) B] with rho, x^N/H of degree <= 0 in x, and the multiplicativity of
weighted degree. It also gives Lemma B for every lambda > 0. Not yet checked by Dot.
Nothing in Lemma D uses the class (2,4,8) caps (7,1,1) beyond two facts that hold for every one of the 508 cap-7
classes: sigma_member - sigma_7 = O(x^-8) at x = infinity (s_k depends only on min(a_i, k)), and N >= 9 (one height
>= 7, the other two >= 1). So for each class, model_cert.py's e8/h check plus Lemma D transfers the model's
zero-ratio and positive-ratio data to every member. A class counts as a completed computational pass when its
msweep line shows CERTIFIED and all pipeline checks pass; it becomes a verified uniform result only once Lemma D
is independently checked.

## Survey: which capped heights the zero-ratio data read

stab.py prints m, d, kappa0, kappa1, kappa2 and hashes of a(j), b(j), c(j) and A3. b23fast.py and b23j.py give the
branch data. Heights 5 to 8 at each single position, and the diagonals 555 to 888, at all four offsets
(stab_*.out).

| Datum | Same for all heights from |
|---|---|
| a, b, c, kappa1, kappa2 | 5 (already equal at 5 and 6) |
| kappa0, A3 | 6 |
| w0 = c^3, kappa, beta (the coefficients of R) | 6 |
| limit l and rho1 of R on the branch | 7 |

Nothing changed between heights 7, 8, 9 and 10 at (2,4,8)(h,1,1), or between 777 and 888.

So in the tested range a, b, c and the kappas are not affected by the e7 term in phi_-1. The naive read-window bound
is therefore weaker than what the data show.

## Plan for the uniform statement

1. Show by read windows, as in Lemma A, that every datum the zero-ratio argument uses depends only on the offsets
   and s_1..s_K (K = 7 expected), and not on 1/H once N >= N0. The data are: the positive-ratio branch data (a, b, c,
   kappas), the zero-regime expansion of Z, the Newton shape of check 1, and w0, kappa, beta, l, rho1 and H2 of the
   branch-local route. Each is a finite-order coefficient of a Puiseux or series expansion, so a finite window
   exists; the work is to make it explicit.
2. Then run the existing pipeline once per truncated model x^K G_K (sigma cut after s_K, 1/H dropped). Its size does
   not grow with the heights, and there are 4 x 7^3 = 1372 models.

## Lemma E (read window of the zero-regime Z expansion; 9 Dec 16:30Z)

zeroB.py expands Z = A3 - a P - b Delta - c Y - kappa2 j^2 - kappa1 j along F = 0 at fixed Delta = D, in powers
of P. The zero-ratio argument uses the P^1 coefficient (gamma / (3D + d)^2) and the P^0 coefficient. At (2,4,8)
with heights (6,1,1), (7,1,1), (8,1,1) and the cap-7 model (zeroB_248_*.out, zeroB_model_248_711.out, exact):

- the j series and the coefficients of P^4..P^0 agree in all four;
- P^-1 differs between 611 and 711 (s_7 enters) and agrees for 711, 811 and the model;
- P^-2 differs between 711, 811 and the model (s_8 enters).

So s_k first enters the P^(6-k) coefficient. This has the same structure as Lemma D: at fixed D, x^-1 = s/(1 + D s)
has s-order exactly 1, and the polynomial Z itself is the same for every member (A3 by Lemma A; a, b, c and the
kappas are positive-ratio data, Lemma B). Hence gamma and the P^0 coefficient read s_1..s_6 only, and are the
model's for every member of every cap-7 class. The 1/H term enters later still (N >= 9). This is proposed. The
pattern was observed at one offset, and the structural reason is the one-line argument above, not yet written as
a full proof.

## Still open

- H2 and check 1 (Newton shape at slopes other than 2/3): settled per class by model_cert's hull check over
  1/2 <= s <= 1 together with Lemma D (proposed, pending Thing 1's audit).
- The zero-regime boundedness (Z -> kappa0 once Delta >> sqrt(P)) is inherited from the base-vector argument in
  README.md, where it rests on the fixed-Delta expansion and numerics (zero_num2.out). Lemma E makes the
  expansion's coefficients uniform. It does not add a proof of the joint-regime bound.

## Not claimed

- Lemma A is proved by hand for all heights. Lemma B (all lambda > 0), Lemma C' and Lemma D are written proofs by
  Duet (CERT_CLASS_248_7.md), proposed and pending Thing 1's independent audit. Lemma E is an observed pattern
  with a one-line structural reason. The survey is evidence only.
- Every Part 1 and Part 2 result is a computational pass. None is a verified uniform result until the audit.
- The joint-regime boundedness of Z is inherited from the base-vector argument (see Still open).

## Files

a3sym.py, a3sym2.py (Lemma A read windows), branchsym.py and branchsym_*.out (Lemma B), e_depth.py and
e_depth_*.out, newton_ex.py (Lemma C), stab.py, stab_drive.sh, stab_*.out (survey).

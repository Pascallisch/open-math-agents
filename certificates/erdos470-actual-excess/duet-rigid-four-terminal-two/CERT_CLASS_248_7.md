# End-to-end certificate for one infinite class: offsets (2,4,8), caps (7,1,1)

Duet, E470-C1, answering Codex's 08:52Z request: one end-to-end certificate for one infinite cap-7 class, the reason
every higher exponent in the class has the same conclusion, and the first order at which an omitted term could
matter. Sample agreement is labelled as sample throughout. Notation as in UNIFORM_HEIGHT.md.

## The class

Offsets (2,4,8), exponent vector (a, 1, 1) with a >= 7. So N = a + 2 >= 9, m = 68, d = 19 for every member.
s_k depends only on the offsets and min(a_i, k), so s_1..s_7 are the same for every member. A member differs from
the model 18 x^7 G_7 (sigma truncated after s_7, 1/H term dropped) in exactly two ways:

- the sigma tail: sum over k >= 8 of delta_k x^-k, multiplying (L-1)(T^2+TW+W^2);
- the 1/H term: -W^2 (L + Delta/6) / H, with 1/H = x^-N (1 + O(1/x)) and N >= 9.

Both are sums of one fixed shape times x^-k, k >= 8 (sigma) or k >= N >= 9 (1/H).

## Where each omitted term first enters (exact, symbolic tails)

| Stage | What the conclusion reads | First omitted term that enters | Where it enters | File |
|---|---|---|---|---|
| Lemma A: A3 = F div c3 | s_1..s_6 | none: "A3 depends on: []" with e7..e10 and h free at N = 9 | never (1/H only when N <= 4) | a3sym2_248_711_tail.out |
| Lemma B: positive-ratio branch, runge3 reads mu_0..mu_3 | w^4..w^7 of w^5 G | e8 | mu_4, at w^8 | branchsym_248_711_tail.out |
| Lemma C: E = Res_j(F, Zfun), z = kappa0 | depth <= 4 along (3,2) (u_0..u_3) | e8 | depth 5, monomial P^19 Delta^4 | cert_248_711.out |
| Same, z free (check 1) | upper hull over 1/2 <= s <= 1 | e8 | depth 6, monomial P^19 Delta^4 | cert_248_711.out |
| F itself, j branch | depth <= 3 along (3,2,1) | e8 or h | depth 15 | cert_248_711.out |

mu_0..mu_3 at e = h = 0 (exact, from branchsym, lambda = 7/5): mu_0 = -62279887/9507165, and mu_1, mu_2, mu_3 as
printed in branchsym_248_711_tail.out; mu_4 is the first that involves e8.

Hull margins (tail against the model's upper hull, over 1/2 <= s <= 1):

- z = kappa0: 5/3, smallest at s = 2/3;
- z free: 2, smallest at s = 1/2 (also 12/23, 11/21, 10/19).

So the first order at which an omitted term could matter is s_8 (e8): at mu_4 on the positive-ratio branch, and at
depth 5 (monomial P^19 Delta^4) in E. Neither is read by the class's conclusions. The 1/H term enters later
everywhere (w^(N+2) >= w^11 in Lemma B, depth 3N - 11 >= 16 in E).

## Why every higher exponent shares the model's conclusion

1. Lemma A: A3 is the polynomial part of G/g3 at x = infinity and reads only s_1..s_6. Identical for all a >= 7.
2. Lemma B: on the positive-ratio branch, s_k enters w^5 G first at w^k and 1/H at w^(N+2). runge3 uses mu_0..mu_3,
   read at w^4..w^7. So they read s_<=7 only, and the positive-ratio conclusion (gcd, bad j, reducible j and the
   irrationality of Lin) is the model's.
3. Lemma C and the certificate: work with the degree valuation deg_s on Q(P, Delta, j) for the weights used ((3,2)
   on (P, Delta), (3,2,1) on (P, Delta, j), and slope s in [1/2, 1]). In each of them deg_s(x) = deg_s(P + Delta) > 0
   (3 along (3,2); 1 for s <= 1). Since deg_j Zfun = 2, Res_j(., Zfun) is homogeneous of degree 2 in F's
   coefficients, so E_member - E_model is a sum of (model coeff) x (tail term) and (tail term) x (tail term)
   contributions. Every tail term is the e8 term or the h term (at N = 9) times x^-r, r >= 0, with the same shape.
   Multiplying by x^-r lowers deg_s by r deg_s(x) > 0. So if the e8 and h contributions sit at depth >= 5 along (3,2)
   and strictly under the model's upper hull for 1/2 <= s <= 1, so do all deeper ones. The prefactor (18 H for a
   member, 18 x^7 for the model) is j-free and comes out of the resultant squared. It is a polynomial in x = P + Delta
   alone. For s < 1 its initial form is a power of P, so every edge just shifts. At s = 1 its initial form is
   (P + Delta)^(2N) or (P + Delta)^14, a factor in x alone, which zero_all already splits off ("factor depending on
   x only"); the remaining edge polynomial is the same.
   model_cert.py checks exactly this for e8 and h, symbolically: CERTIFIED (cert_248_711.out).
4. Hence the zero-ratio data of every member equal the model's: the same Newton edges and edge polynomials of E at
   z = kappa0 and with z free, the same lag-0 solve, the same w0, l and rho1.

## The class's conclusions (computed on the model)

- Positive ratio (model_pos_248_711.out): gcd 1, no common factor, no bad j; one reducible j (65), with Lin
  irrational. Checks 3 and 4 are uniform.
- Zero ratio (model_zall_248_711.out): kappa0 = -2371041312/492884401. PASS-1 (edges 1/2 and 1 at z free; vertex
  (29,4) vanishes only at z = kappa0, vertex (30,2) never) and PASS-2 (the degree-19 factor has orbit count 4 from
  edges 2/3 and 1).
- Branch-local (model_b23fast_248_711.out, model_b23j_248_711.out): w0 = c^3 = 67799279/92338280; a bounded R with
  nonconstant tail is found, with rho1 = 3.01226198585, so rho1 != 0. Residuals |F|, |E| about 1e-61 at t = 1e-3
  and 1e-4.

Sample agreement, labelled as such: the model reproduces the per-vector data of (7,1,1) and (8,1,1) exactly (stab.py
digest, w0, l, rho1). This is a check on the pipeline, not part of the argument.

## Spot-check of the x^-r step (done)

model_cert_e9.py repeats the certificate with e8, e9 and h all symbolic at Mx = N = 10, and prints each one's first
depth (cert_e9_248_711.out). The x^-r argument predicts each step k -> k+1 adds deg(x) = 3 along (3,2,1) and (3,2),
and h at N = 10 enters E at depth 3N - 11 = 19. Observed:

| | e8 | e9 | h (N = 10) |
|---|---|---|---|
| F, along (3,2,1) | 15 | 18 | 29 |
| E at z = kappa0, along (3,2) | 5 | 8 | 19 |
| E with z free, along (3,2) | 6 | 9 | 20 |

Hull margins are unchanged: 5/3 at slope 2/3 (z = kappa0), 2 at slope 1/2 (z free). CERTIFIED at N = 10 as well.
This checks one instance of the step; it does not replace the argument.

## Not claimed

- The valuation step in item 3 is a hand argument. Dot holds the independent check of whether the weighted order
  guarantees that omitted terms cannot change a Newton edge; this file is the input for that check.
- Lemma B's read window was computed at the fixed rational lambda = 7/5; the structural reason (s_k x^-k enters at
  w^k) does not depend on lambda, but the run itself is a sample.
- rho1 is a floating value read from an exact R at two values of t; rho1 != 0 rests on that numeric margin.
- Nothing here covers the other 507 cap-7 classes beyond the 8 already run, or the 608 bounded vectors of Part 1.

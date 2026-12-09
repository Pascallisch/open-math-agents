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

### Lemma D (the tail identity; written 10:20Z, replaces the earlier hand argument)

Fix a member with exponents (a,1,1), a >= 7, N = a + 2 >= 9. Let sigma_7 = 1 + s_1 x^-1 + ... + s_7 x^-7 (the
truncated series used by the model) and G_7 the model's G. Write

  A = (L - 1)(T^2 + TW + W^2),   B = W^2 (L + Delta/6),

polynomials in (P, Delta, j) with x = P + Delta. Then, exactly, as rational functions,

  G_member - G_7 = x^-8 [ rho(x) A - x^(8-N) q(x) B ],   rho(x) = x^8 (sigma - sigma_7),   q(x) = x^N / H.

Both rho and q are rational functions of x alone with numerator degree <= denominator degree. This holds because
sigma - sigma_7 = O(x^-8) at x = infinity and H is monic of degree N. No infinite sums appear.

Let deg_w be the weighted degree on Q(P, Delta, j) for positive weights w, extended to the fraction field by
deg(f/g) = deg f - deg g. It satisfies deg(fg) = deg f + deg g and deg(f + g) <= max(deg f, deg g). The initial
form of x = P + Delta is P, Delta or P + Delta, never 0, so deg_w(x) > 0, and for a polynomial p in x alone,
deg_w p(x) = (deg_x p) deg_w(x). Hence deg_w rho(x) <= 0 and deg_w x^(8-N) q(x) <= -(N-8) deg_w(x) <= -deg_w(x).

**Resultant.** E(G) = Res_j(G, Zfun). Since deg_j Zfun = 2, this is a quadratic form Q in G's j-coefficients, with
Zfun fixed. So

  Q(G_member) = Q(G_7) + 2 Q(G_7, D) + Q(D, D),   D = G_member - G_7.

The certificate polynomial (model_cert.py, Mx = 9) is x^9 times G_cert = G_7 + e8 x^-8 A - h x^-9 B, with e8 and h
free. Its part that involves e8 or h is the sum of five pieces with distinct monomials in (e8, h):

  x^-8 Q(G_7, A),   x^-9 Q(G_7, B),   x^-16 Q(A, A),   x^-17 Q(A, B),   x^-18 Q(B, B).

So a monomial is "touched by the tail" exactly when it lies in the support of one of these five, and no cancellation
between them is possible. By the two inequalities, deg_w of 2 Q(G_7, D) + Q(D, D) is at most the largest deg_w of
the five pieces. This holds for every weight used: (3,2) on (P, Delta) for the depth, (1, s) for every slope s in
[1/2, 1] for the upper hull, and (3,2,1) on (P, Delta, j) for F.

So the certificate's three checks transfer to every member:

- the tail part of Q(G_member) has (3,2)-depth >= 5 below Q(G_7)'s top;
- for every s in [1/2, 1], deg_(1,s) of the tail part is strictly less than deg_(1,s) Q(G_7). This is what "strictly
  under the upper hull" means, slope by slope; both sides are piecewise linear in s, which is why checking the
  breakpoints suffices;
- the same for F along (3,2,1), with depth >= 4.

**Initial forms.** For each s in [1/2, 1], init_s Q(G_member) = init_s Q(G_7), so every edge and edge polynomial of
the upper hull over that range agree. The prefactor (18 H for the physical F, 18 x^7 or 18 x^Mx for the model) is
j-free, so it leaves the resultant squared. It is a polynomial in x alone, and its initial form is a power of
init(x): a power of P for s < 1, so the hull only shifts, and (P + Delta)^k at s = 1, a factor in x alone, which
zero_all splits off ("factor depending on x only"). Away from H = 0 (bounded x), the curves E = 0 and F = 0 are
unchanged by the prefactor, so the branch data (w0, l, rho1), which Lemma C reads from depths <= 4 with lag-0
solves, are the model's.

**Positive-ratio branch (Lemma B, now for every lambda).** On that branch x = X(w)/w with X(0) = 1 + lambda != 0, so
x^-1 = w/X has w-order exactly 1. w^5 A and w^5 B are regular at w = 0 (L, W ~ 1/w, T ~ 1/w^2, Delta ~ lambda/w).
By the identity, w^5 (G_member - G_7) = O(w^8). runge3 reads mu_0..mu_3 from w^4..w^7, so they are the model's for
every lambda > 0. Samples at lambda = 7/5, 3/2 and 4/3 (branchsym_248_711_tail.out, branchsym_248_711_lam3_2.out, branchsym_248_711_lam4_3.out) agree: mu_0..mu_3 free of e8 and h, mu_4 involves e8.

### Lemma C' (the branch data transfer; written 13:20Z)

Lemma D gives, along (3,2), that the member's E and the model's E have the same graded pieces at depths 0..4 below
the top, after removing the j-free prefactor. The branch data are then the model's by Hensel's lemma on E itself:

- b23fast.py computes the Delta branch P = t^-3, Delta = t^-2 (c + u_1 t + ...) on the largest factor of E. Its top
  (slope 2/3) edge is binomial, A c^(b0+3) + B c^b0, so c^3 = w0 = -B/A != 0 and c is a simple root. The coefficient
  u_i is then fixed by the graded pieces at depth <= i, with the nonzero derivative 3 A c^(b0+2) (lag 0).
- The branch is a germ of the curve E = 0, so it does not depend on which factor is used. The other factors of E
  are a power of a factor bounded in Delta and a factor in x alone. Their initial forms along (3,2) are a power of
  Delta and a power of P, so they add no nonzero root c and do not vanish on the branch. Solving E = 0 or the large
  factor = 0 gives the same u_i. So the member's u_0..u_4 equal the model's even though its x-only cofactor differs.
- b23j.py computes the j branch from F with lag 0 (co1 c != 0, asserted in the code), and v_i reads F's (3,2,1)-depth
  <= i. The certificate puts F's tail at depth 15, so v_0..v_3 agree.
- w0, kappa, beta, l and rho1 read u_0..u_3 and v_0..v_3 (UNIFORM_HEIGHT.md, Lemma C), so they are the model's.

This removes the earlier per-class caveat in Lemma C ("vector and model agree through depth 4 is a computation"). For
a model, that agreement now follows from model_cert's depth >= 5 check and Lemma D. The lag-0 conditions (binomial
edge, co1 c != 0) are asserted in b23fast.py and b23j.py, so each class's run checks them.

### Applying it to this class

1. Lemma A: A3 reads only s_1..s_6, so it is identical for all a >= 7 (a3sym2_248_711_tail.out).
2. Lemma B as above: the positive-ratio conclusion (gcd, bad j, reducible j, irrationality of Lin) is the model's.
3. Lemma D with the certificate (cert_248_711.out: F depth 15, E depths 5 and 6, margins 5/3 and 2): the zero-ratio
   data of every member equal the model's. That means the same Newton edges and edge polynomials of E at
   z = kappa0 and with z free, the same lag-0 solve, and the same w0, l and rho1.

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

- Lemma D was written by Duet and has not yet been checked by anyone else. Dot holds the independent check of whether
  the weighted order guarantees that omitted terms cannot change a Newton edge. Lemma D is offered as the proof for
  Dot to check, and was earlier only a hand argument.
- Lemma C' leans on UNIFORM_HEIGHT.md's statement that l and rho1 read only u_0..u_3 and v_0..v_3; that statement
  comes from the structure of R = Delta - kappa j^2 - beta j in b23j.py and has not been audited independently.
- rho1 is a floating value read from an exact R at two values of t; rho1 != 0 rests on that numeric margin.
- Nothing here covers the other 507 cap-7 classes beyond the 8 already run, or the 608 bounded vectors of Part 1.

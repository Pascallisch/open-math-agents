# Zero ratio, terminal exponent two: towards a uniform-in-height argument

Status: one rigorous lemma (A3) and a survey. Not a proof for all heights.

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

## Not claimed

- Lemma A is the only part proved for all heights. The survey is evidence, not a proof that the other data stabilise.
- The read window in step 1 is not done for the positive-ratio data, the Z expansion, the Newton shape or the branch
  data.

## Files

a3sym.py, a3sym2.py (Lemma A read windows), stab.py, stab_drive.sh, stab_*.out (survey).

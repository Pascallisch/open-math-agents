# Two fresh prime blocks over a fixed deficient cofactor

Let T be an odd fixed cofactor, S=σ(T), A=77T, B=64S, D=A−B>0. For the C=231 excess-six target, seek 64σ(t)−77t=1 with t=Tq^a r^b, q<r distinct fresh primes, a,b≥1. Require q,r∤77T. The arithmetic below uses the equality and gives a finite characterization at arbitrary exponents; no unrestricted solution search is claimed.

Saturation and r≥q+2 imply the strict bound

    D q² − 2Bq − A < 0.                                      (1)

The prefix Tq^a must also have 77Tq^a−64σ(Tq^a)>0. Indeed a nonpositive difference would make the final positive residual at least B(r^{b−1}+...+1)>1.

For any fixed q<r set w=(q−1)(r−1), C=Bqr−Aw, x=q^a, y=r^b. Multiplying the target equation by w and completing the rectangle gives the exact equivalence

    (Cx−Br)(Cy−Bq) = w[Bqr + A(B−w)].                    (2)

Here C≠0: otherwise reducing Bqr=Aw modulo r gives r|A(q−1), impossible because r is fresh and q<r. Given q,r, enumerate signed divisor pairs of the right side, reconstruct x,y by the displayed linear factors, and test their exact prime-power forms. If the right side is zero, there is no solution: a vanishing factor would make the equality hold for every value of the other prime power, including exponents 0 and 1. But the residuals obey R_{j+1}=rR_j+Bσ(q^a), so two consecutive residuals cannot both equal 1. The same argument applies with q and r exchanged. Thus both exponents are handled without an exponent cutoff.

There are only finitely many q,r for fixed T. Bound q by (1). If A(q−1)>Bq, even the saturated q block is deficient, and

    r < A(q−1) / [A(q−1)−Bq].

If A(q−1)<Bq, monotonicity of σ(q^a)/q^a makes the admissible first-block exponents finite; taking the largest deficient first block gives a bound on r by saturation. The equality A(q−1)=Bq would imply q|A, impossible for a fresh q. This is a finite characterization, not a cost claim: the bounded r range and the factorization in (2) can still be very large.

## Verified square-square slice

In the narrower a=b=2 case, after q is chosen write F=B(q²+q+1), G=Aq²−F>0. The equality is

    G r² − F r − (F−1)=0.

Thus Δ=F²+4G(F−1) must be a square, and (F+√Δ)/(2G) must be an integer; afterward check fresh-prime conditions. `two_square_block_exact.py` applies (1) to the 61 deficient cores obtained by deleting one square base from the director's original 61-base control. Its largest q bound is 17841. It checks 29336 fresh prime q values, including 14216 with a deficient first square block, and finds no integer r even before primality checks. The exact algebraic positive control is A=401, B=278, q=5, r=7; it is a test of the inversion, not a cofactor for this problem. The result is restricted to these 61 cores and square-square completions.

The linear-block inversion was already developed in this project; this completed-product expression is a repackaging for two simultaneous prime powers, with no priority claim. The director independently excluded every first-square case even with arbitrary larger-prime exponent; the square-square replay above is a narrower independent check.

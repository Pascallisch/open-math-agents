# A factor-free output-square test for the coupled gap-six family

Internal existence-lead deduction, 2026-12-07. It applies to the director's finite-height gap-six family and the existing inverse split; no full arm, E942 witness or Dot approval is claimed.

Fix either physical H with A=104 sigma(H), B=105H. Suppose distinct fresh primes t,r,r+6 and exponent a>=2 solve the actual equation. Let m=sigma(t^a), and let m0 be its odd part. Reducing the full equality modulo m gives

    B t^a r(r+6) = −157 (mod m).

Thus the actual input/output factors force

    [B t^a(r+3)]² = D_t := B t^a(9B t^a−157) (mod m).

If a solution exists then gcd(B,m)=1: any common prime divides 157 by the full equality, but 157 does not divide B for the stated physical seeds. Also gcd(t,m)=1. Consequently, computing the Jacobi symbol (D_t/m0) requires no factorization of m0: value −1 rules out this t for every possible r. Value 0 or +1 is not sufficient for a solution, and 0 is not rejected by the Jacobi test alone. The exact congruence holds for every height, including the director's locally surviving a sets.

For a physical local control use the rank-14 H and t=359683477264373 at a=2. The replay proves t prime by Pocklington witness 2 with certified prime factor 61438523>sqrt(t) of t−1, and recomputes the true output

    m=t²+t+1=129372203816991088483212347503.

The actual prefix Ht² is deficient and passes both gcd filters. This t lies in the exact inverse interval and passes its modulo 105, 11 and 13 t-projections. But gcd(D_t,m)=1 and (D_t/m)=−1, so no integer r, at any size, can complete it in the gap-six shape. It fails some other small-prime projections too; the calculation illustrates the global output test rather than exhibiting a candidate that survives every known wheel.

For an exact positive algebraic control with altered coefficients, A=967, B=1385, t=5, r=11 and s=17 satisfy

    967 sigma(5²) sigma(11) sigma(17) = 1385·5²·11·17 +157.

Here the output modulus is 31, the derived square congruence holds and its Jacobi symbol is +1. This is a planted identity, not an E942 solution or physical cofactor assertion.

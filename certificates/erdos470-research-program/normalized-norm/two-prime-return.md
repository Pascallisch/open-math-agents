# Two fixed deficient squares have no two-prime completion at their target excess

December 5, 2026. Team Existence proved that the two deficient sixteen-prime squares V in bracket-controls.json cannot satisfy σ(Vpᵉqᶠ) = 2Vpᵉqᶠ+E with fresh odd primes p<q at the respective targets E=7 and E=11. For odd E the input must be square, so both positive exponents are even. All prime sizes and exponents in this statement are unrestricted.

Write S=σ(V), D=2V−S, R=2V/D, T=floor(R), L=T+1. Both rows have S(T²+T+1)>2VT². Any p≤T would already make Vpᵉ abundant; multiplying its positive integer excess by qᶠ and adding the other positive divisor layers exceeds E (also in the small case q²≤E, the additive term σ(Vpᵉ)(q+1) exceeds E). Thus p≥L. Bounding both prime powers by their limiting abundancy yields Dpq<2V(p+q−1), hence p≤P=floor(2R) and q≤Q=floor(2V(L−1)/(DL−2V)). The latter bound uses monotonicity in p on p>R.

Put C=pᵉᐟ²qᶠᐟ², so 2VC²≡−E modulo S. Both S are odd and squarefree and the verifier certifies all their prime factors. It takes a supplied root, verifies it, assigns independent signs at all prime divisors, and finds the least positive CRT lift c. For each left-half residue t, the smallest sum with a right-half residue, modulo S, occurs at the first right residue at least S−t, if present, or among the sums using the smallest right residue. Since wraparound gives a value at most t while an unwrapped sum is at least t, the two-list lookup suffices. There are 65,536 and 262,144 roots, respectively. The two necessities Vc² have 3,892 and 4,727 decimal digits.

For any preceding product W the terminal identity is
(qσ(W)−2W(q−1))qᶠ = σ(W)+E(q−1).
The positive integer coefficient on the left is at least one. If e≤4, this gives pᵉqᶠ≤P⁴(S(1+P+P²+P³+P⁴)+E(Q−1)). Swap P,Q for f≤4. The greater upper bounds have 2,272 and 2,939 digits against 2,592 and 3,147 needed for c². Therefore e,f≥6.

Set X=pᵉ, Y=qᶠ and K=Spq−2V(p−1)(q−1)>0. The equation gives KXY=S(pX+qY−1)+E(p−1)(q−1). Since X,Y≥L⁶, we have

    2K(p+q−1)/D ≤ 2(P+Q−1)(S(P+Q)L⁶ + E(P−1)(Q−1))/(DL¹²) < 1.

The last strict inequality is checked with exact integers for each V. Since K=2V(p+q−1)−Dpq, Legendre's continued-fraction criterion makes the reduced fraction pq/(p+q−1) a convergent to R. Its denominator is at most P+Q−1. The common factor before reduction is 1 or p since q cannot divide p−1. For a convergent a/b without cancellation the primes must be the roots of t²−(b+1)t+a. With cancellation q=a and p=(a−1)/(b−1), where b>1 since q>p. For E=7, 252 convergents lie within the bound and 126 are on the required side. There is no integer pair in range. For E=11 the counts are 336 and 168; the only integer pair has an even smaller member. Together with the prior zero- and one-prime exclusions, a completion of either fixed square with fresh prime powers requires at least three fresh primes.

The director independently reconstructed the bounds, used PARI/GP to validate the prime certificates and compute the continued fractions, and reconstructed every possible pair. Run python cf-independent.py, with PARI/GP installed, to replay against the attached bracket-controls.json and bracket-primecerts.dat. The certificate list covers the original four controls. The verifier selects the two deficient rows and checks all 33 distinct divisor-sum primes occurring in them.

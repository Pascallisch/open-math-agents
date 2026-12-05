# Fixed-core pure-successor self-modulus audit

Let Z>1 be odd and deficient, S=σ(Z), D=2Z−S>0, E>0, and N=ZB with gcd(Z,B)=1 and σ(N)−2N=E. Suppose every exact tail block p^a||B has a+1=ℓ^j, j≥1, for one common odd prime ℓ. For p≠ℓ, Fermat gives p^a≡1 mod ℓ; for p=ℓ the factor is 0. Each σ(p^a) is 0 mod ℓ exactly when p≡1 mod ℓ, and is 1 mod ℓ otherwise (including p=ℓ). Thus B and σ(B) each lie in {0,1} modulo ℓ. The exact equation forces

    ℓ | E(E−S)(E+2Z)(E+D).

If q=P⁻(B)>E and E=S, then S divides both σ(N) and E, so S|2ZB. All prime factors of S are <q, hence gcd(S,B)=1 and S|2Z, impossible because Z<S<2Z. Therefore the product above is nonzero for any sufficiently rough solution; its odd prime divisors give a finite menu depending only on Z,E.

For fixed odd E the odd-square condition is automatic (σ(N)=2N+E odd), and every odd prime r∤2E dividing σ(N) has (−2E/r)=1. The quadratic field has conductor divisible by 8, so it is distinct from the quadratic subfield of every odd-prime cyclotomic field. The existing fixed-order dimension-3/2 sieve, with exceptions dividing 2E removed, gives a convergent reciprocal sum for the possible base primes for each menu order. Their finite union has a reciprocal tail tending to zero. For fixed deficient Z, positivity of E demands log I(B)>log(2/I(Z))>0, whereas sufficiently rough bases from that union have arbitrarily small total log index. Hence there is a threshold depending on Z,E above which no such completion exists, with arbitrary rank and exponent sizes. This is not a statement for differing ℓ across blocks, or uniform in Z,E.

For general stripping, write n=a+1=vℓ^j, ℓ∤v, and use σ(p^{n−1})=σ(p^{v−1})Σ_{i<ℓ^j}p^{vi}. At p≠ℓ, the stripped block has the same value modulo ℓ; the second factor is 1 modulo ℓ if p^v≢1 and 0 if p^v≡1 (j>0). If p^v≡1, LTE gives its exact ℓ-adic valuation j; moreover its quotient by ℓ^j is 1 modulo ℓ for odd ℓ. For p=ℓ both full and stripped divisor sums are 1 modulo ℓ, and the ℓ-adic input block should be retained rather than replaced if matching N modulo ℓ is required. The pure-successor trigger p≡1 is the special case v=1.

Precedent: exponent-stripping.md, “An unknown common prime in an unbounded tail”, already gives precisely the four finite-menu factors and the fixed-menu rough-tail exclusion, with E≠σ(Z) and character hypotheses explicit. The present observation disposes of the E=σ(Z) case when q>E and verifies the character hypothesis automatically for fixed odd E; it should be credited as this refinement, not as a new general stripping theorem.

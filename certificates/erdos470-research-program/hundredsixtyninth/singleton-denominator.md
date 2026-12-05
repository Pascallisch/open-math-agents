# A split-prime denominator for a singleton odd block

Write N = 3H with 3∤H, and H = Bq, where B is an odd square and q∤B is prime. A target excess 2w with w ∈ {1,7} gives 2σ(H) = 3H+w. With D = 3B−2σ(B) this is equivalent to

    D(q+1) = 3B−w.

Here D is odd and 1 modulo 4. Because the right side in the divisor-sum equation is nonzero modulo 3, q ≡ 1 modulo 3. Consequently D ≡ 1 modulo 3 and D ≡ 1 modulo 12. For w = 1 the right side of the displayed product is positive. For w = 7 with 7²|B it is again positive. At any prime ℓ of D not dividing 3w, reducing the product yields 3B ≡ w modulo ℓ, forcing `(3w/ℓ)=1` since B is a nonzero square modulo ℓ. In the E2 case every prime factor of D therefore splits in the field of √3. Also B ≡ 1 modulo 8 gives 3B−1 ≡ 2 modulo 8, so the 2-adic valuation of q+1 is exactly one. In the E14 case 7²|B gives v₇(D) ∈ {0,1}, and this valuation is zero exactly when q supplies the unique factor 7 of σ(H). The 7-free part of D is 1 modulo 3 and a square modulo 7. The [independent audit](e14-singleton-denominator-audit.md) gives the resulting 7 and 49 residue classes and proves them using quadratic reciprocity.

The split-denominator screen is at arbitrary rank and exponent in B. It tests input-side deficit D rather than `σ(H)`, to which the previous factorwise character tests apply. Neither local screen solves the equality.

## A constructive double test at deficit one

Any odd square B coprime to 3 with 2σ(B) = 3B−1 gives two explicit tests. If q = 3B−2 is prime, then N = 3Bq has excess 2 and is odd weird. If q = 3B−8 is prime and both 11 and 13 are absent from N, then N = 3Bq has excess 14 and is odd weird. The candidate prime is coprime to 3B, since B is odd and q ≡ 1 modulo 3. The first consequence uses the fact that distinct odd proper divisors cannot sum to 2. The second uses the existing E14 whitelist, with no 9 as 3∥N. B = 1 does not give a prime in either test. This is an exact sufficient condition, not an announcement of any B.

A useful upstream obstruction applies to any fixed square anchor A. Write B = A p^{2e} for fresh prime p and e ≥ 1, and set S = σ(A). Then modulo p²,

    2S + D ≡ −2S p (mod p²),
    p | 2S + D,
    (2S + D)/p ≡ D (mod p).

For the actual core A = 5²7⁴89²97⁴, Team Existence identified 2S+1 = 3·223·186017091894287. Neither non-3 prime passes the quotient test (residues 212 and 669 respectively). Thus this core plus one new even block cannot deliver the deficit-one construction at any exponent. This does not establish the absence of other anchors or multiblock generators.

# A uniform cofactor theorem for a range of positive excesses

Let N=A u^a v^b be odd as in the [two-prime theorem](theorem.md). Fix an even gap d=v−u≥4 and any positive integer E≤(d−1)²/3. For each integer L≥2 there are explicit c(d,L)>0 and U(d,E,L), uniform over all exponents and over all other prime factors, such that

    σ(N)−2N=E and u≥U(d,E,L) imply A>c(d,L) u^min(a+b,L).

For example the theorem includes every positive E for every fixed even d≥1+√(3E) with d≥4. Weirdness need not be assumed. It is a necessary restriction on the factorization of an actual candidate, including when E is greater than two. It does not rule out candidates with sufficiently large cofactors or with no eligible pair.

For e=a=b odd and u>d+1, the valuation formula in the linked proof shows cancellation requires (d²−1)^e|E, impossible in this range. For every other exponent pair, let j≥3 be the order selected in the interpolation and unequal-exponent proofs. At d≥4 this requires no exceptional order. For **each** primitive prime ℓ of d^j−1 the polynomial gcd of f and g modulo ℓ has degree one. Since the Bézout polynomials are not both zero at u modulo ℓ, the cancellation identities force v_ℓ(E)≥v_ℓ(M). Every such prime occurs in Φ_j(d), with valuation at most v_ℓ(M): one of S_b(d) and S_a(−d) vanishes via the selected order. More precisely, the relevant numerator is d^n−1 for even n or for evaluation at d, and d^n+1 for odd n at −d. In each case the cyclotomic polynomial Φ_j divides that numerator as a polynomial in d. The denominator d−1 or d+1 is coprime to every prime of order j≥3.

For completeness if an odd ℓ|Φ_j(d) has multiplicative order t<j, then j=tℓ^i, i≥1, and v_ℓ(Φ_j(d))=1. Indeed in the Möbius product for Φ_j, v_ℓ(d^s−1) is zero unless t divides s, and otherwise equals v_ℓ(d^t−1)+v_ℓ(s/t) by odd-prime lifting of the exponent. Möbius inversion of the last term gives one on positive powers of ℓ and zero elsewhere. Since t|ℓ−1, this ℓ must be the largest prime factor P of j. All prime factors of Φ_j(d) are odd because d is even. The primitive part of Φ_j(d) is therefore at least Φ_j(d)/P, which is strictly larger than

    (d−1)^φ(j)/(φ(j)+1) ≥ (d−1)²/3.

Here P−1 divides φ(j), φ(j)≥2, and each complex factor d−ζ for ζ primitive of order j has modulus strictly greater than d−1. Cancellation would force the entire primitive part to divide E. This contradiction establishes the uncanceled fixed-exponent cofactor bound with the E-dependent thresholds in the interpolation proof.

For uniformity choose u≥max(E,d+2,5). Every partially saturated H=A p^s satisfies σ(H)<2H since otherwise E≥2H≥2u. Hence σ(A)<2A as well. In the proof of uniformity for E=2, the final term in the joint saturation identity is now E(u−1)(v−1)/(u^av^b), strictly below 2E/u^(2L) when both exponents are ≥L+1. This again gives A>u^L/7. In the other large-exponent case use

    [σ(H)q−2H(q−1)]q^t=σ(H)+E(q−1)<2A p^s+2Eu.

For t≥s+L≥3 and u≥max(E,5), 2Eu<u^t/2, giving the same bound A>u^L/2^(L+2). The remaining finite list of pairs has a common threshold and positive minimum constant, as before.

Team Nonexistence found the primitive-part bound and the mirrored equal-power valuation. The director independently checked both and combined them with the uniform exponent estimates, including the positive-excess changes in the saturation identities. Dot's review is pending.

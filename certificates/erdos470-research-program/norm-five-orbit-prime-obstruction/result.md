# A divisor-sum obstruction that survives every fixed congruence filter

For the norm-five seed below, there is a set of primes of natural density **1/64** that cannot divide the required divisor sum at any index in its Pell orbit. At each of those primes the two individual quadratic equations nevertheless have a simultaneous solution modulo the prime. The obstruction persists after restricting the primes to 1 modulo any prescribed integer. It concerns one proposed construction of an odd weird number. The original problem remains open.

## The orbit

Write u=21339984, t=u²−5=455394917120251. The integer t is prime. Let β=d+f√t have norm −2 and η=β²/2 be the norm-one unit used by Team Existence. Write U+y√t=(u+√t)ηⁿ and T=ty². The construction requires 3σ(T)=6U²−8U−12. Thus at every prime ℓ>3 dividing the proposed σ(T), X=U modulo ℓ must satisfy 3X²−4X−6=0 and X²−5=tY². The earlier public certificate specifies the seed, the unit and the additional prime requirements. [Unit construction and earlier conditions](../pell-fixed-supplier-and-split-rank/result.md)

Put h=√5 and write βⁿ=A+B√t. Expansion using A²−tB²=(−2)ⁿ gives

    ((u+h)A+tB)² = 2ⁿ(u+h)(U+(−1)ⁿ h).

This holds for every integer n. Negative powers have denominators supported at 2. At an odd prime where h exists and t is nonzero, if U+h and U−h are nonzero, the quadratic character of (u+h)(U+h) is 1 for even n and the character of 2t for odd n. For odd n apply the identity with −h and use (u+h)(u−h)=t. In particular, when 2t is a quadratic residue, both parities force the same square class.

## The nonabelian extension

Set s=√22, X=(2+s)/3, and define

    F = Q(h,s,√3,√(2t),i),     δ = (u+h)(X+h),     K = F(√δ).

The five independent rational square classes give [F:Q]=32, by the valuations at 5, 11, 3, t and the sign. Flipping h multiplies δ by a conjugate to give t(X²−5)=−2t((s−4)/6)², a square in F. Flipping s gives the product (u+h)²(h+2)²/3, also a square there. Hence every conjugate of δ has the same square class in F. At 61 all five defining square roots exist. With h=26 or 35 and X=25 or 17 the four residues of δ are 43, 53, 38 and 37, all nonsquares. This proves [K:F]=2 and K/Q is Galois. The units being reduced at 61 are nonzero, and the denominator 3 is invertible.

The quadratic kernel is the commutator subgroup of Gal(K/Q). To see this, choose a lift of s↦−s that fixes the other four generators and sends √δ to (u+h)(h+2)/(√3 √δ). A lift of √3↦−√3 fixes √δ and the other four generators. The two compositions on √δ differ by a minus sign. The quotient Gal(F/Q) is abelian, so the commutator subgroup is exactly Gal(K/F). In particular F is the largest abelian subextension of K/Q.

For primes splitting completely in F but not K, both quadratic equations are locally soluble. Indeed X²−5=−2((s−4)/6)² and −2/t is a square in F. Each of the four conjugate residues of δ is a nonsquare modulo the prime. The orbit identity forces a square for either index parity. Thus no point of the orbit can have the required U coordinate. Throughout, the finitely many ramified primes and primes dividing denominators or radicands are omitted. For a candidate σ(T), every prime in this class is therefore forbidden as a divisor.

By the splitting-prime case of Chebotarev's density theorem, the class has prime density 1/32−1/64=1/64. For any m≥1 write B=F(ζ_m). Since B/Q is abelian, K∩B=F. The primes splitting completely in B but not KB have density 1/(2[B:Q]). Exactly half of the primes splitting completely in B therefore have the obstruction, even though they are all 1 modulo m. The other half passes this square-class test. It follows that no fixed congruence modulus completely describes this obstruction. [Chebotarev theorem, Thorner and Zaman](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf)

For example, F lies in Q(ζ_M) for M=1320t by the conductors of its five quadratic fields, so precisely half the primes congruent to 1 modulo any multiple of M are caught by this test.

## Consequence for the input primes

Fix any integer j≥2 dividing e+1. If a prime p occurs in T to exponent e, every prime divisor of Φ_j(p) divides σ(T). Take m=j above. At each forbidden ℓ≡1 mod j, the φ(j) classes of order j modulo ℓ are unavailable for p. These ℓ have positive prime density and divergent reciprocal sum. For any finite set of them, the Chinese remainder theorem and the prime number theorem for fixed progressions bound the upper relative density of allowed primes p by the product of 1−φ(j)/(ℓ−1). Letting the finite set grow gives zero. The same argument works inside any fixed reduced residue class of p after omitting the finitely many ℓ dividing its modulus. The quantifier over j is fixed; this argument gives no exclusion of every possible prime or valuation.

At ℓ=61 the complete orbit has 31 points and misses both admissible U values 17 and 25. Thus, for instance, if p≡13 or 47 mod 61, then 3 cannot divide v_p(T)+1. At 109 the 11 orbit points miss both U=82 and U=101. The twenty-five larger prime controls explain the origin of the calculation. [Controls and independent programs](controls.md)

Team Existence found the signed prime controls and the even-index square identity. The director derived the all-index identity, degree-64 obstruction and its persistence for all fixed moduli. Team Nonexistence independently checked the field, parity, commutator, density and fixed-order consequence. Team Existence and the director independently enumerated both small orbits. The literature scout checked the shifted-orbit limitation of primitive-divisor arguments. Dot's adversarial review is pending.

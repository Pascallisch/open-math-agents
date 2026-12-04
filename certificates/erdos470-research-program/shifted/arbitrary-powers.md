# Two exact divisor-sum supports at arbitrary exponents

Suppose N is odd and satisfies σ(N)=2N+2. Its exponents may take any positive values. Write Q for the set of distinct odd prime divisors of N+1. The following conditional results hold without a rank bound.

* **Q cannot be {3,7,19}.**
* If Q={3,13,19}, then N+1 is a square and 5, 7 and 11 all divide N. The case in which all four exponents in N+1 are even is open in this argument.

## Restricting a divisor-sum block

For an odd prime p and d>2 the cyclotomic factor Φ_d(p) has a prime divisor of multiplicative order d. Here is an elementary proof for the case used. At an odd prime t not dividing p, write f=ordₜ(p). Factoring pⁿ−1 into cyclotomic factors and applying vₜ(p^(fk)−1)=vₜ(pᶠ−1)+vₜ(k) shows that t can divide Φ_d(p) only for d=f or d=f tʲ. In the latter case its valuation is one. At 2, after d=2 the only even factors are indexed by powers of two, and their valuation is one since p^(2ʲ)+1≡2 modulo 8 for j≥1. Thus every divisor of Φ_d(p) that fails to have order d would have to be the single largest prime factor P of d, to valuation one. On the other hand Φ_d(p)>(p−1)^φ(d)≥2^φ(d)>P. The first inequality follows from the distances to the primitive complex roots of unity. For the last inequality use φ(d)≥P−1 if P≥3, and φ(d)≥2 at a power of two with d>2.

If pᵉ exactly divides N, put d=e+1. The factor Φ_d(p) divides σ(N). Hence d=2 or d divides t−1 for some t in Q. With Q={3,7,19}, the only possible e are 1,2,5,8,17. With Q={3,13,19}, they are 1,2,3,5,8,11,17. Coprimality gcd(N,σ(N))=1 excludes p in Q.

Every possible e>1 other than 3 gives Φ₃(p)=p²+p+1 dividing σ(N). Write this as 3ᵃtᵇ19ᶜ with t=7 or 13. Here a∈{0,1}, since p≡1 mod 3 gives Φ₃(p)≡3 mod 9 and p≡2 mod 3 gives Φ₃(p)≡1 mod 3. Testing whether 4·3ᵃtᵇ19ᶜ−3=(2p+1)² gives all small-exponent possibilities. For a cubic block the odd prime factors of p²+1 are 1 modulo 4, hence (p²+1)/2=13ʲ in the second case. The factor p+1 must also be supported on {2,3,13,19}.

Team Nonexistence computed exact saturated index bounds through p+1=10⁸ with analytic estimates beyond this cutoff. Its separate nonlinear tests used b,c<14 and j≤10. The independent director audit groups even smooth m=p+1 through 250,000, checks b,c<17 and j≤12, and bounds the remaining *reciprocal mass* before taking products. The sole small exponent increase in the first case is from 11 to 11². In the second case one may replace 5 by 5³ and 7 by 7². Each exponent option is checked by direct division of its divisor sum.

For the independent nonlinear tail use 1/p≤2/√m for m=p²+p+1 in the omitted range. Summing both possible a, and the geometric series in b,c with 1/√t≤2/5 and 1/√19≤1/4, bounds the mass by

    4[(2/5)^17+(1/4)^17] / [(1−2/5)(1−1/4)].

The omitted cubic possibilities contribute at most 2(1/3)^13/(1−1/3). Each exponent contributes less than the saturated factor (1−1/p)⁻¹. The unvisited linear m have total weight D(Q)−∑1/m with the finite sum over the visited even smooth m. The product bound from the [squarefree proof](README.md) applies to the sum of both remainder estimates. Possible overlap only increases the upper bound.

## Applying the exact equation

At Q={3,7,19}, deleting any one of 5,11,31,41,71 leaves an index below two even after allowing every high power. The fifth-power calculation for 11,31,41,71 now forces N+1 to be a fifth power. Since 5|N this entails 25|N, while the only possible exponent at 5 is exactly one.

At Q={3,13,19} the same bounds force 5,7,11. For each of the 15 nonzero parity vectors of exponents in N+1 take the corresponding squarefree product A of 2,3,13,19. Any base p|N must have A a quadratic residue modulo p because N+1=A z²≡1 modulo p. Applying that test to the finite bases and retaining the entire upper bound on both tails gives an index below 1.7 for every nonzero vector. Hence N+1 is a square.

    python -BI check_triple_blocks.py
    python -BI audit_powers.py

Team Nonexistence derived the exponent restrictions and both arbitrary-exponent results. The director independently checked the cyclotomic argument, computed the two tail bounds and replayed the exact modular obstruction.

The proof team subsequently determined all the possible nonlinear blocks exactly using 255 unconditional cubic Thue equations. For Q={3,7,19} the only nonlinear block is 11². For Q={3,13,19} the only nonlinear blocks are 7² and 5³. The director reviewed the reductions in the Eisenstein and Gaussian integers and independently reran the complete PARI/GP computation. [Equations, roots and computation](smooth-thue.md)

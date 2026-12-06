# Audit: reciprocal-mass supplier tradeoff

Fix even M, D>2, 1<α<D/2 and Y=x^D. Assume the actual support contains eligible primes r≡1 (mod M) in [2x,x^α] with reciprocal mass at least λ₀>0. A supplier is a prime q∈(Y/2,Y] with q≡1 (mod M), q≡−1 (mod r), occurring to an odd exponent in N. The conclusion below is conditional on the previously audited seed, tail-fit and low-excess reduction.

For each r, CRT supplies one reduced class modulo Mr. All these moduli are distinct and at most Mx^α, which is below sqrt(Y/2)/log^B Y for every fixed B once x is large. Apply the θ-weighted Bombieri–Vinogradov theorem at Y and Y/2. For any prescribed A, the total maximal error is O_{A,M,D}(Y/log^A Y). A class with fewer than a fixed positive fraction of its expected prime weight in (Y/2,Y] incurs error ≫_M Y/r; hence

    Σ_{bad r} 1/r = O_{A,M,D}(log^(−A) Y).

Equivalently one may use the π form of Bombieri–Vinogradov with exponent A+1: a bad class then costs ≫Y/(r log Y), losing one logarithm. In either version, every nonbad r has ≫_M Y/(r log Y) distinct prime suppliers before accounting for the actual support.

Any one q can supply at most K_D=ceil(D)+1 distinct such r: their product divides q+1≤Y+1 and each is at least 2x. Suppose at most ηY/log Y candidate q are absent from the support or have even exponent. If a nonbad r is disabled, at least c_M Y/(r log Y) such q incidences have been lost. Bounded supplier degree gives

    Σ_{disabled r} 1/r ≤ (K_D/c_M)η.

For sufficiently small fixed η depending on λ₀,M,D, the retained odd-exponent suppliers therefore service r of reciprocal mass at least λ₀/2. Since every r≥2x, there are at least λ₀x distinct surviving r. They all divide N and σ(N), so their product, at least (2x)^(λ₀x)=exp(Ω_{λ₀}(x log x)), divides positive E.

If the previously constructed proper-sum interval and exact tail-fit hypothesis apply, a non-semiperfect N has E=O_{H,M}(x⁴/log x), contradicting this product for large x. This is a tradeoff: the supplier omissions may be a sufficiently small positive proportion on the Y/log Y scale, but the selected r must carry fixed positive reciprocal mass across the expanding interval [2x,x^α]. On the original fixed shell [2x,3x], that mass tends to zero, so this does not repair the false o(Y/log Y) fixed-shell statement.

For the complete progression r≡1 (mod M), the reciprocal mass in [2x,x^α] tends to log α/φ(M), by the prime number theorem in arithmetic progressions. Thus a fixed fractional reciprocal omission is allowed there as long as a positive λ₀ remains. The assumptions do not force such mass in an arbitrary support, do not replace the tail-growth/fit condition, and do not establish the general odd first-abundance conjecture.

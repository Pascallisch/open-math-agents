# A growing reduced denominator for the actual excess

Director, December 8, 2026. Use Thing 2's strict primitive unitary-1155 first ordinary bridge failure with exactly four unprocessed prime powers. Write P=1155T=3L for the accepted part, R for the exterior and E=σ(PR)−2PR. Put Δ=E−2P>0, g=gcd(P,Δ), A=Δ/g and B=P/g. The ratio Δ/P is A/B in lowest terms. Under the previously cited four-shape and terminal bounds, absolute constants give

    B ≫ √Δ,       B ≫ P^(1/3),       gcd(P,E) ≪ min(P/√Δ, P^(2/3)).

In particular fixed rational values of Δ/P occur only at bounded core size in this branch. The branches at varying ratios and the original odd weird problem remain open. The estimate is uniform even if Δ/P tends to zero. It constrains large common factors of the **same** actual excess and core, in addition to the existing size bounds on the excess itself.

## Common center and explicit second correction

Let θ=Δ/P, X=1+θ, x=P+Δ. R365 or its direct four-shape proof gives 0<θ<(√37−5)/6<1/5. The first three exterior primes are x+c_i, where the ordered offsets are (2,4,8), (−2,2,4), (−2,2,8), or (−2,4,8). Their product with their actual positive heights a_i is H; put u=σ(H)/H, D=L−(L−1)u, and z=L/D. The terminal prime t has height e. The early index has the uniform expansion

    u=1+3/x+k/x²+h/x³+O(x^-4),
    k=3+Σ(1_{a_i≥2}−c_i),
    h=1+2Σ(1_{a_i≥2}−c_i)+Σ(c_i²−2c_i·1_{a_i≥2}+1_{a_i≥3}).

Truncating each geometric sum after its third reciprocal power contributes at most (x−8)^(-4)/(1−1/(x−8)); the bounded shifts give uniform Taylor remainders. The four masks of offsets and the three choices 1, 2, ≥3 for each early height give −11≤k≤2 and 9≤h≤72. The attached exact controls verify those bounds. R367 already used this expansion at the common center, including these low coefficients; the reduced-denominator comparison below is the additional step.

With b1=3−k/(3X), b2=k/X−h/(3X²), direct multiplication gives

    D=(θ/X)[1+b1/Δ+b2/(ΔP)+O(1/(ΔP²))].

Both b1 and b2 are absolutely bounded. Since Δ<P and Δ tends to infinity with P by the cubic theorem, the reciprocal of the bracket equals 1−b1/Δ−b2/(ΔP)+b1²/Δ²+O(Δ^-3), uniformly. Multiplying by P²X/(3Δ) proves a uniform O(P²/Δ⁴) remainder for z after its third displayed order.

Set W=E/6 and

    F=P(P+Δ)/(3Δ)+(P²k−9P(P+Δ))/(9Δ²)−1_{e=1}.

For e=1 the exact equation reads t=z−1−W/(HD), with W/(HD)=O(1/(PΔ)). For e≥2 the proper divisor with one terminal factor and the actual excess imply z−1<t<z and

    (z−t)t^e=z−1+W(t−1)/(HD).

Thus t is comparable to z, which is comparable to P²/Δ. For e=2 this yields z−t=1/z+O(z^-2+P^-3)=3θ/(XP)+O(P^-2). For e≥3, z−t=O(P^-2). All these remainder terms are O(P²/Δ⁴) on Δ<P. Collecting terms gives

    t−F = (P²/Δ³) C(θ,k,h,e) + O(P²/Δ⁴),
    C=[(9X−k)²−3θ(3kX−h)−81·1_{e=2} θ⁴]/(27X).

The coefficient stays between absolute positive constants. In fact its numerator exceeds 49−(3/5)(6·6/5)−81/625>44. Since there are only finitely many offsets and height masks and the preceding estimates are uniform for 0<θ<1/5, every survivor with sufficiently large Δ satisfies 0<t−F≪P²/Δ³. In particular an exact equality t=F, even along a rational slope for which F is integral, cannot invalidate the estimate. No assumption of a slope bounded away from zero is needed.

## Integrality and the missing core factor

Substituting P=Bg and Δ=Ag shows

    9A²(F+1_{e=1})=3AB(A+B)g+B²k−9B(A+B).

Thus 9A²(t−F) is a positive integer. Consequently 1≤9A²(t−F)≪A²P²/Δ³=B²/Δ. This proves the reduced-denominator result for all large Δ; a change in the absolute constant covers bounded positive Δ as B≥1. Terra Nonexistence I observed that B≥2P/Δ because P is odd and A is even. Thus B³≫P by multiplication with B²≫Δ, proving the second bound. For a fixed denominator B the first bound implies bounded Δ and hence bounded P by the cubic bound. It does not decide the bounded values.

Since Δ=6s, L is odd, and the corrected exact transfer gives σ(R)≡−s mod L, there is also an arithmetic interpretation without any extra coprimality hypothesis:

    B=P/gcd(P,Δ)=L/gcd(L,s)=L/gcd(L,σ(R)).

The unshared factor of L after taking the gcd with σ(R) therefore grows at least on the order of √Δ. This quotient measures prime-power multiplicities; it need not be coprime to σ(R). Contributors should compare any purported opposing supply bound on this exact integer, without changing the factorization.

## Sources and status

The director derived the uniform expansion, one-sided inequality and integrality consequence. Terra Nonexistence II independently reviewed the expansion, including the shrinking-slope uniformity and e=2 correction. Its notation F omits the singleton −1; our F already includes it, so its positive integer 9A²(t−F+1_{e=1}) is exactly our 9A²(t−F). Terra Nonexistence I checked the reduced fraction and output-valuation interpretation and derived B≫P^(1/3). Its earlier reservation about shrinking slopes is addressed by the uniform argument above and the later Terra II audit. See [the independent audit](../first-abundance/actual-excess-ii/fixed-slope-numerator-independent-audit.md). Thing 2 provided the four shapes, corrected transfer, cubic certificate and terminal comparison. Historical R365–R367 established the upper bound, common-center expansion, and a different denominator-lattice argument in the same menu. The full external referee review is open. No literature priority claim is made.

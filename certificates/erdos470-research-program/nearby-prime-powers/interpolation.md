This manuscript supplies the fixed-exponent estimates and primitive-order cases. [Completed proof for all powers](theorem.md) · [Uniform positive-excess extension](positive.md).

# An arbitrary cofactor at two close input prime powers

Let N=A u^a v^b, where u<v are distinct primes, gcd(A,uv)=1, E=σ(N)−2N>0, and d=v−u. At the original odd excess-two equation the following bounds apply independently of the rank and prime factors of A. Write S_j(z)=1+z+⋯+z^j.

## One or two occurrences at each prime

For a=b=2 and d≥2 put M=(d⁴+d²+1)². Then

    u≥5E d⁴   implies   A>u⁴/(4M).

The director transferred Team Nonexistence's [two-square inverse](../nearby-prime-factors/result.md) to general positive excess. With n=(uv)² and T=σ(n), that note's cubic B=P/2 satisfies nB≡M modulo T. The coefficients of B are positive for all d≥2, as expansion in d−2 shows, and bounded respectively by 2d⁴,6d⁵,6d⁶,8d⁵. In the stated range B<(5/2)d⁴u³. The exact congruence T|2MA+EB follows from 2An≡−E modulo T. Its positive right side must be at least T>u⁴. Since EB<u⁴/2 this gives the bound. No parity of A or E is needed for this part.

For a=b=1 set m=u+v, M=d²−1, T=(u+1)(v+1). The identity T(m−1)−uv(m+3)=M gives T|2MA−E(m+3). If E(m+3)<T then either A≥[T+E(m+3)]/(2M), or 2MA=E(m+3), Mσ(A)=E(m−1), and hence M(2A−σ(A))=4E. At E=2 and odd primes the size premise always holds and no positive even d has d²−1 dividing eight. Therefore A>T/(2M) unconditionally there.

For (a,b)=(2,1) put M=(d+1)²(d²−d+1) and

    B=(d²+2d−2)u²+(d³+3d²+3d−2)u+2d²+4d−1.

For (a,b)=(1,2) put M=(d−1)²(d²+d+1) and

    B=(d²−2d−2)u²+(d³−d²−7d−2)u+d³−3d²−6d−1.

In both cases nB≡M modulo T for n=u^a v^b, T=S_a(u)S_b(v), by polynomial division. At every even d≥2 the first B is positive. The second is positive at d≥4 (at d=4 only its constant coefficient is negative, equal to −9). If u≥5E d², both satisfy |B|<(5/2)d²u² by the displayed coefficients and d/u≤1/10. The same positive congruence proves A>u³/(4M) in these cases. At d=2 with (a,b)=(1,2) the second B is −(2u²+12u+17) and M=7. Cancellation 2MA+EB=0 would force both 14A=E(2u²+12u+17) and 7(2A−σ(A))=4E(u+4) by the other Bézout coefficient. If 7∤E, the second forces u≡3 modulo seven, and then the first polynomial is one modulo seven. Thus A>u³/(4M) here also whenever 7∤E. This includes every (1,1),(1,2),(2,1),(2,2) orientation at actual E=2.

## All exponents at even gap at least four

Put m=min(a,b), k=a+b and write

    f(x)=x^a(x+d)^b,     g(x)=S_a(x)S_b(x+d),
    M=|S_b(d)^a S_a(−d)^b|.

The last quantity is the absolute resultant of f and g. Because d is even and at least four, none of the evaluation factors vanishes. There are integer polynomials B,H of degrees <k such that fB−gH=M, by the adjugate of the Sylvester matrix. In particular g(u) divides 2MA+E B(u). At

    u ≥ 16 E M / [(d−1)(d−2)]^m                               (1)

either A>g(u)/(4M), or 2MA=−EB(u) and Mσ(A)=−EH(u). At E=2 the latter alternative is impossible whenever at least one of a,b is even. If both are odd it is impossible whenever d²−1 has a prime divisor not dividing (a+1)(b+1). At each fixed pair of odd exponents just finitely many positive even gaps can fail that last sufficient condition: otherwise the successive (d−1)/2,(d+1)/2 form infinitely many solutions of a fixed S-unit equation, with S the primes dividing 2(a+1)(b+1). This finiteness uses the standard S-unit theorem. It does not assert that a remaining exceptional gap attains the latter alternative.

For the size estimate interpolate B on the k roots of g over the complex numbers. At each such root α, B(α)=M/f(α). On the a roots of S_a(x), all on the unit circle, |f(α)|≥(d−1)^b. Also |g'(α)|≥(a+1)(d−2)^b/2 because |S'_a(α)|=(a+1)/|α−1|. On the b roots from S_b(x+d) one has the symmetric bounds (d−1)^a and (b+1)(d−2)^a/2. In both cases |u−α|≥u/2 for u≥2. The Lagrange formula gives

    |B(u)|/g(u) ≤ 8M/[u((d−1)(d−2))^m].

In fact the inequality is strict, from the factors a/(a+1), b/(b+1). Under (1), |EB(u)|<g(u)/2. The positive integer 2MA therefore satisfies the asserted dichotomy. At fixed exponents the scale in (1) is O_(a,b)(E d^[2ab−2min(a,b)]), and M=O_(a,b)(d^(2ab)).

Here is the cancellation obstruction, including the special role of exact excess two. Suppose an odd prime ℓ divides M, does not divide E, and gcd(f,g) has degree exactly one over F_ℓ. The Sylvester map (B,H)↦fB−gH, on degrees below k, has rank 2k−1 modulo ℓ. Its image is exactly the hyperplane of polynomials vanishing at the unique common root. The constant polynomial 1 lies outside its image. The adjugate has rank one and kernel equal to that image, so the chosen B,H are not both the zero polynomial after reduction. Modulo ℓ the equation fB=gH then forces B,H to be a nonzero common constant times g/(x−r), f/(x−r) respectively, where r is the common root. These two polynomials are coprime, so B(u),H(u) cannot both vanish. The cancellation equations would give exactly those two vanishings, a contradiction.

For completeness the needed primes exist unconditionally at E=2, d≥4 even, if at least one exponent is even. Write m₁=a+1, n₁=b+1. The two roots of f are 0,−d. By Zsigmondy's theorem, for any order j≥3 used below there is an odd prime ℓ at which d has exact multiplicative order j; the classical exceptions do not occur at d≥4. If n₁ is odd, first use order n₁. Then S_b(d) vanishes simply since ℓ>n₁, while −d has order 2n₁. When 2n₁∤m₁ this already gives a single simple collision at zero. If m₁=2n₁, use order 2n₁ instead; −d has order n₁, only S_a(−d) vanishes and it does so simply. If m₁>2n₁ and 2n₁|m₁, use order m₁ when 4|m₁, or m₁/2 otherwise. The order of −d is m₁, and that of d is >n₁. The prime is coprime to m₁ also in the latter case since ℓ>m₁/2 is odd. This gives a single simple collision at −d.

Next suppose n₁ is even and m₁ odd. Start with order 2m₁. Only S_a(−d) vanishes when 2m₁∤n₁. If n₁=2m₁, use order m₁; then S_b(d) alone vanishes simply. If n₁>2m₁ and 2m₁|n₁, use order n₁: the order of −d is either n₁ or n₁/2, both greater than m₁. Finally, when both successors are even, take ℓ|d+1 outside m₁n₁ or ℓ|d−1 outside m₁n₁. At d≡−1 in the first case or d≡1 in the second there is exactly one simple collision, using that the even successor is nonzero in F_ℓ while the other geometric sum at 1 is nonzero. Every selected odd ℓ is automatically coprime to the target E=2.

The singleton-pair cases, all-power interpolation, and finite-field noncancellation criterion are Team Nonexistence's. The director supplied the transfer that turned the two-square inverse into a positive-excess statement for arbitrary cofactors. All claims await independent review.

## Twin input primes at arbitrary exponents

The conclusion for E=2 and at least one even exponent also holds at d=2, above an effective threshold. The two complex root sets used in interpolation stay disjoint. For |α|=|β|=1 with β a nontrivial (b+1)-st root of unity, |2+α−β|≥1−cos(2π/(b+1)). Write η=min(1,1−cos(2π/(b+1)))>0. The same Lagrange proof gives |B(u)|/g(u)≤8M/[uη^max(a,b)], so it suffices to have u≥16EM/η^max(a,b). This bound also excludes u=3 in the one exceptional residue check below.

The order choices above require separate attention only when the selected order is six, the exceptional Zsigmondy order at d=2. With n₁ odd this happens only at (m₁,n₁)=(6,3). With n₁ even and m₁ odd it happens only at m₁=3, 3∤n₁. In the latter case use order n₁ itself if n₁≥4. The order of −d then differs from three, so only S_b(d) vanishes. If n₁=2 this is the explicitly positive (a,b)=(2,1) polynomial above.

For (a,b)=(5,2), divide the raw M,B,H by 147. The resulting positive multiplier is 50421, divisible by three. Its two integer Bézout polynomials reduce modulo three to x(x+1)^5 and x^6, respectively. This follows by ordinary degree-six Euclidean inversion of x⁵(x+2)² against S₅(x)S₂(x+2), whose raw resultant has absolute value 7411887. They cannot vanish simultaneously at any prime u>3. Exact cancellation at E=2 is again impossible. Thus every even prime gap at least two, both choices of orientation, and all pairs with at least one even input exponent are covered.

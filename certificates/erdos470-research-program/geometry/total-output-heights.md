# Absolute height inequalities for the complete divisor-sum support

Let N be a positive integer with E=σ(N)−2N>0. Take the reduced fraction V=σ(N)/E=X/Y, and for each pᵉ exactly dividing N put U=σ(pᵉ) and G=gcd(X−Y,U−1). Thus each base p with e>vₚ(E) divides its own G. If E does not divide 2N, V is a nonintegral positive rational and is multiplicatively independent of every positive integer U>1. A dependence Vⁱ=Uʲ for nonzero integers i,j would make V a positive integral root of an integer.

For every finite prime s put xₛ=vₛ(V)log s, yₛ=vₛ(U)log s, Sₛ=vₛ(σ(N))log s. Include all primes with any nonzero coordinate. For each U multiplicatively independent of V define

    D(U)=∑_{s<t}|xₛ yₜ−xₜ yₛ|.

The following inequalities hold without fixing any of the input primes, output primes, numbers of factors, or exponents:

    log²(G+1) ≤ 4D(U)/3,
    ∑_{independent U} log²(G+1)
      ≤ (4/3) [ (∑ₛ |xₛ|) log σ(N) − ∑ₛ |xₛ| Sₛ ].

For summation, apply the triangle inequality to each determinant and use ∑ᵤ yₛ=Sₛ. Dropping dependent blocks is harmless since all summands on the right before collection are nonnegative. The term G can contain prime divisors of N from other blocks as well as the corresponding base p.

## The plane of the two rational numbers

Write vₛ=(xₛ,yₛ), c=∑vₛ/2, B=∑[−vₛ/2,vₛ/2] and Z=B+[−c,c], using Minkowski addition of line segments. Multiplicative independence gives rank two and hence ordinary planar convex bodies. For integer (i,j), the support function of Z equals the logarithmic height of VⁱUʲ, namely log max(numerator,denominator) in lowest terms: this is (∑|vₛ·(i,j)|+|∑vₛ·(i,j)|)/2. Both V and U are congruent to one modulo G, and their denominators are units. If G=1 the height is at least log 2 for a nontrivial positive rational. Otherwise the numerator and denominator of any nontrivial integer combination are distinct positive integers congruent modulo G, so their maximum is at least G+1. The open body log(G+1) Z° contains no nonzero integer lattice point. Consequently log²(G+1) area(Z°)≤4 by Minkowski’s convex body theorem. For the elementary area argument, any planar set of area greater than 1 has two distinct points differing by an integer vector, by integrating its translates on a unit square. Apply that observation to one half of the open symmetric convex body.

The area of B is D(U). Adding a segment increases area by the segment length times the width perpendicular to it; carrying this out one segment at a time yields the sum of absolute pair determinants. Bisect B along the line through 0,c (choose any line if c=0) and let C be one closed half. Its area is D(U)/2. Both ±c belong to C, and central symmetry gives B=C∪(−C). Thus C−C contains B+c and B−c, hence their convex hull Z. Eggleston’s planar inequality states area(C)area(((C−C)/2)°)≥6. Since polarity reverses inclusion and scales reciprocally, D(U)area(Z°)≥3. This proves the universal coefficient 4/3. With exactly two independent coordinate directions B is a parallelogram and c is a vertex in the nonnegative-coordinate case. Then C is a triangle, the containments are equalities, and the area inequality has equality. The area bound is sharp. Attainment by an arithmetic example is open. [Böröczky, Makai, Meyer and Reisner, *On the volume product of planar polar convex bodies*](https://doi.org/10.1556/sscmath.50.2013.2.1235)

## An elementary independent estimate at excess two

Here V=M=N+1 is an integer. Set L=log M, l=log U and δ=∑ₛ|yₛ−lxₛ/L|/2. The vector y−lx/L has coordinate sum zero, so its height norm is δ. By the height triangle inequality, h(VⁱUʲ)≤|Li+lj|+δ|j|. The preimage diamond at radius log(G+1) has area 2log²(G+1)/(Lδ). The lattice-free argument gives log²(G+1)≤2Lδ≤2D(U); the final inequality follows by expanding Lyₛ−lxₛ=∑ₜ(xₜyₛ−xₛyₜ). This direct proof uses no polar-body inequality. The director first obtained the sharp two-output hexagon and the arbitrary-support 3/2 coefficient by Mahler’s theorem. The half-body argument above improves the general coefficient to 4/3.

Let g₀=gcdₛvₛ(M). In a dependent block, write U=Bⁱ, M=Bʲ for some integer B>1 and coprime i,j. Since p|U−1 and p|M−1, B≡1 mod p. The equality vₚ(U−1)=1 and LTE give e=1+vₚ(j)−vₚ(i), hence every dependent repeated base divides g₀. The sum of log p over distinct such bases is at most log g₀. If M has an odd prime factor, there is at most one dependent linear base: U=p+1=Bⁱ forces i=1 because B>2 and B−1 divides p, and among powers of the maximal common primitive integer for M there is at most one with one less prime. For E=2 and every remaining p the global estimate specializes to

    ∑ log²(G+1) ≤ (4/3)[2∑_{s<t}xₛxₜ + log(2)∑_{s odd}xₛ].

If M is dominated on the logarithmic scale by one prime power, this restricts the combined sizes of all independent input bases. It does not exclude diffuse outputs or unbounded ranks.

The director and Team Nonexistence independently derived the signed-valuation sum from the joint geometric result. The elementary diamond and unrestricted-rank formulation are Team Nonexistence’s. The director introduced the zonotope; Team Nonexistence supplied the Eggleston half-body sharpening and the all-positive-excess specialization. [Arithmetic and geometric checks](check_output_heights.py) · [Receipt](output-heights-check.txt)

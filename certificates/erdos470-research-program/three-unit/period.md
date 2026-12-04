# The same zero-density set of exponent successors at all split primes

Fix odd squarefree u, positive E₀, and an odd N=u m² satisfying σ(N)=2N+E₀s² with gcd(s,N)=1. Let χ be the primitive quadratic character of the square class −2uE₀, and let f be its conductor. Define

    D = lcm(f, rad(2uE₀)),       M = lcm(D, p−1 for every prime p dividing D).

If t is a prime divisor of N for which χ(t)=+1 and e=vₜ(N), **no positive divisor of e+1 is −1 modulo M**. In particular every such e+1 avoids all prime divisors that are −1 modulo M. The allowed integers therefore have natural density zero, uniformly for all these t in the fixed (u,E₀) family. This result leaves many small exponents available.

Write Sₙ(x)=1+x+⋯+x^(n−1). For every unit x modulo D, S_M(x)≡0 modulo D. At an odd prime power pᵃ dividing D, if x≠1 modulo p then φ(pᵃ) divides M, so (x−1)S_M(x)=xᴹ−1 proves the claim. If x≡1 modulo p, lifting the exponent gives vₚ(S_M(x))=vₚ(M) for x≠1, and x=1 gives the same result directly. At the 2-part, for odd x and even M the valuation is at least v₂(M), by the two-adic lifting formula or by successive difference-of-square factorizations. Thus whenever d≡−1 modulo M,

    x S_d(x) = S_(d+1)(x)−1 ≡ −1 modulo D.

This M is the smallest length annihilating the geometric sum simultaneously for every unit. Taking x=1 forces D to divide the length. At each odd p dividing D, lift a primitive nonidentity residue modulo p to a unit modulo D. That residue forces p−1 to divide the length.

If d divides e+1, S_d(t) divides σ(tᵉ), hence σ(N). The sum is positive and odd when d≡−1 modulo M. Since χ(t)=+1, t is a unit modulo f and χ(S_d(t))=χ(−1)χ(t)=−1. Every prime dividing D is coprime to S_d(t). For a prime of D other than t this follows from the local geometric identity. If t itself divides D, use S_d(t)≡1 modulo t. Consequently every prime q dividing S_d(t) is coprime to 2uE₀. Such q cannot divide s, since the original equation would also force q|N. From (2um/s)² ≡ −2uE₀ modulo q it follows that χ(q)=1. Multiplication contradicts χ(S_d(t))=−1.

For the density statement, the sum of reciprocals of primes −1 modulo M diverges by Dirichlet's theorem in its reciprocal-sum form. Integers avoiding any finite subset of those primes have density equal to the product of 1−1/p over that subset, which tends to zero. There is no inference of nonexistence from density zero.

At excess 6 and squarefree kernel 3 the modulus M is 12. At excess 22 and the same kernel it is 660. The argument also applies in the field of discriminant −3. The director derived the common period. Team Nonexistence checked its sharpness and identified how to include split bases dividing D outside the conductor. The program `local_checks.py` checks the period and the negative-inverse identity directly.

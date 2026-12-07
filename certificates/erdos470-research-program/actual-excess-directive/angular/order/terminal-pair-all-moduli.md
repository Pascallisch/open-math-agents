# Terminal primes can satisfy every prescribed finite congruence test on one physical prefix

Fix the genuine deficient prefix F=Ht² of Terra Existence with t=1000000000000000079 and the trap H from [the seed certificate](../../../existence/e942-20261207/terra-e942-small-remainder-crt.md). Write C=104σ(F), D=105F. Here gcd(C,D)=gcd(CD,157)=1, C is even, D is odd and divisible by 3 and 5, and C≡157 mod 3. The exact two-singleton equation is

    C(r+1)(s+1)−Drs=157.

**Theorem.** For every positive integer m there exist distinct arbitrarily large primes r,s, both fresh for F, such that the displayed equation holds modulo m. They can be chosen so that gcd(Frs,σ(Frs))=gcd(σ(Frs),105·157)=1. Thus this prefix passes every fixed finite set of necessary congruences obtained by reducing the equation, even with genuine primes and these two support conditions. The prime choices depend on m. The theorem supplies neither a single pair satisfying the integer equation nor primes inside a finite interval required by an Archimedean bound.

**Proof.** Enlarge m to include the prime divisors of 2·105·157·F. At a prime power ℓ^e exactly dividing this enlarged modulus, choose a residue r and set

    d=(D−C)r−C,       s=[C(r+1)−157]/d,       s+1=[Dr−157]/d.

For odd ℓ≥7, exclude r=0,−1 and every zero of the three displayed linear polynomials d, C(r+1)−157, Dr−157 mod ℓ. None is identically zero by the two gcd hypotheses, so at most five residues are forbidden. Any surviving r makes d, s, s+1 and r,r+1 units. For ℓ=5, D≡0, and the only exclusions needed are 0, −1 and 157/C−1. For ℓ=3 take r=1; the assumptions imply s=1 mod 3. At ℓ=2 take r=1; d and the numerator of s are odd, giving an odd s. At each power, lift r arbitrarily within this residue and evaluate the same quotient using the unit denominator. Multiplying it out proves the equation at that precision. The Chinese remainder theorem gives simultaneous invertible residue classes for both variables. For every odd prime of F·105·157, the two successors are also units.

By Dirichlet's theorem on primes in arithmetic progressions choose r prime in its class, greater than σ(F), the prime divisors of the enlarged modulus, t and 157. The class for s may now be augmented by s≡1 mod r since r is coprime to that modulus. Choose a prime s>r+1 and σ(F) in the resulting invertible class. This prevents r dividing s+1 and s dividing r+1. The choices of magnitude prevent either dividing σ(F). The local conditions keep all primes of F·105·157 out of both successors. The two original gcd conditions on F and σ(F) now give the two claimed physical gcds with σ(Frs)=σ(F)(r+1)(s+1).

Terra Existence supplied the physical prefix and the first simultaneous input-prime local checks, including lifts to arbitrary precision. The director extended the proof to unrestricted moduli using the displayed linear fractional function, then to actual primes with both support conditions using Dirichlet. Fixed finite sieves can still reject individual pairs, and the fixed-prefix integer factorization remains available. The result identifies a precise limit to a purely local exclusion of the whole prefix.

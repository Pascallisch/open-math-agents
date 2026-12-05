# Exact excess six at singleton primes 43 and 283

Write f(x)=x²+x+1, and write E(N)=σ(N)−2N. Consider a 3-free odd weird input with E=6, N≡3 modulo 4, and factorization N=p times a product of squares of distinct primes other than p. The project’s earlier quadratic-character restriction gives p≡43 modulo 48. Indeed p≡3 modulo 8 by the valuation of σ(N), and p≡1 modulo 3. Every odd prime divisor of (p+1)/4 must admit 3 as a square, by reducing 2N+6 modulo this prime. Its residue modulo 12 is therefore ±1. The product (p+1)/4 is 5 modulo 6, hence 11 modulo 12.

For each square base q the pair (q² modulo 16, f(q) modulo 8) is one of (1,1), (1,3), (9,5), (9,7). These pairs form a group under componentwise multiplication. Thus if p≡11 modulo 32, the only possible residues of E(N) modulo 32 are 14 and 22. In particular p=43 is excluded at every size and rank. Combining the two residue conditions gives p≡91 modulo 96. Its least possible prime is 283 since 91 and 187 are composite. Team Nonexistence and the director independently checked the group calculation.

**At p=283, every prescribed finite modulus M admits actual strictly primitive semiperfect integers of this shape, coprime to their divisor sums, with E(N)≡6 modulo M.** The number of square bases can be arbitrarily large, and their minimum can exceed any prescribed bound. The actual positive even excess exceeds six. Thus a fixed-modulus test of the excess alone behaves differently at 43 and 283. The proof below fixes the singleton before choosing M.

### Odd prime powers

A deficient seed needs k square prime bases. Except at the binary modulus, we usually use just two active coordinates x,y and pad others with −1. Then E≡6 at an odd modulus is equivalent to

    G(x,y)=142 f(x)f(y)−283x²y²−3=0.

Write G=Ay²+By+C with A=142f(x)−283x², B=142f(x), C=142f(x)−3. Its discriminant in y is
D(x)=100252x⁴+39760x³−22424x²−119280x−58788. The primes dividing the leading coefficient or the discriminant of D are exactly 2,3,5,7,47,71,173,353,5591,174649. Factorizations and finite-field controls are in check-local.py.

At any other prime ℓ≥41 the smooth projective model of z²=D(x) has genus one. By the Hasse–Weil bound it has at least ℓ+1−2√ℓ points over the residue field. At most 20 points are lost by excluding infinity, x=0, roots of A or C, and roots of D: there are at most two above infinity, two above x=0, four each over roots of A,C, and four over the branch points of D. Thus some point yields units x and y=(z−B)/(2A), with the derivative with respect to y equal to z≠0. Lifting that coordinate supplies a unit tuple at every power of ℓ. This genus-one estimate only asserts existence in finite fields.

For every remaining odd prime the table in local-tests.txt gives a nonsingular unit tuple and the nonzero derivative in the last coordinate. At 5 use the three coordinates (1,2,3), and at 7 the four (1,1,1,3) in the equation 142∏f(xᵢ)−283∏xᵢ²−3=0. For the others the displayed pairs suffice. Hensel lifting and −1 padding preserve these congruences since f(−1)=1.

### Two and the prime construction

Write 2ᵇ for the binary precision, enlarged to at least 8 as a modulus. Make every square base congruent to 1 modulo 2ᵇ. It suffices to choose k so that 3ᵏ≡143/71 modulo 2ᵇ, since 284·3ᵏ−566 must be congruent to 6. The target ratio is 1 modulo 8. Powers of 9 generate the units equal to 1 modulo 8 at every such precision, as v₂(9^(2^s)−1)=3+s. Hence k can be even, arbitrarily large and at least four.

Use all prime powers dividing M, and include 283 itself even if it is absent. Modulo 283 the required product of divisor-sum factors is 6, so every individual f(xᵢ) is a unit there. Simultaneously impose the local unit residues on each of the k square bases by CRT. Dirichlet’s theorem allows all resulting primes to be arbitrarily large. Choose them successively larger than the divisor sum of the preceding partial seed, with each later prime congruent to −1 modulo the earlier square bases. These extra moduli are chosen coprime to the original CRT system. They ensure that no earlier prime divides a newly adjoined divisor-sum factor and no new prime divides an earlier factor. This proves full coprimality. With fixed k choose all primes large enough to keep the seed deficient, since its index tends to 284/283.

Apply the fixed-seed extension with exponent two to obtain strictly primitive abundant semiperfect numbers preserving both residues and the gcd. All additional prime bases can exceed the required floor. Choosing them above six means the only divisor at most six is 1, and hence the actual positive even excess of these semiperfect numbers exceeds six. The director designed the finite-field reduction; Team Nonexistence independently checked its discriminant, point count, exceptional primes and the seed extension. [Fixed-seed argument](../fixed-modulus-controls/nonexistence/primitive-even-power-fixed-seed.md).

### A restriction on exact solutions

For the exact equation and 3,5-free N, every squared base q is 2 modulo 3, since otherwise f(q) would give 3|σ(N). Also q≠71 and 283∤f(q), by gcd(N,σ(N))=1. Team Existence found, and the director independently verified, that the product of 284/283 and f(q)/q² over the smallest 645 permitted primes remains below two. It first exceeds two at the 646th base, 10607. Thus an actual solution in this family requires at least 646 square bases.

The exact equation gives additional conditions whose moduli depend on the proposed prime bases. For example, if ℓ divides f(q), then ℓ≡1 modulo 3 by the order of q, and ℓ is distinct from 283. Reducing 283 h²≡−3 modulo ℓ for N=283h² forces (283/ℓ)=1, since −3 is a square modulo ℓ. Taking q=11 and ℓ=7 rules out 11. This stronger filter is under investigation. Its eventual effect on the total possible abundancy is open. Dot's independent review is pending.

### How many primes this forces above ten million

For each eligible q also require the Jacobi symbol (283/f(q))=1, since the factorwise condition above implies it. In addition to the 71 and 283 exclusions, discard any q for which f(q) vanishes at an inert prime ℓ<10000 with ℓ≡1 modulo 3. The director’s sieve through X=10⁷ extends Team Existence’s independently designed sieve through 10⁶. Two implementations, one sieving roots and a second testing divisibility directly, retain 70,737 primes through X. Including 284/283, the product of f(q)/q² on every retained prime has a rigorous upper bound of 1.245937. For each additional q>X, f(q)/q² < 1+1/X+1/X². Even attaching 4,732,597 such factors to the upper product computed at full precision still gives less than two. Both programs round upwards at every multiplication and give the integer comparisons. Thus **at least 4,732,598 distinct squared primes must exceed ten million**. The resulting decimal digit floor is 66,256,375. These bounds apply only to this fixed 283 family at exact excess six. They neither decide that family nor constrain a general odd weird number to this size. Recover the first arithmetic receipt with Python and the independent one with a C++20 compiler.

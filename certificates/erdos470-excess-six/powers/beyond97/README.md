# Four cofactor primes above 113 at excess six

Suppose N=3ᵃm, a≥2, m squarefree, gcd(m,30)=1 and σ(N)=2N+6. Then **at least four distinct prime divisors of m exceed 113**, and at least three exceed 211. The exponent a, the number of prime factors of m and the largest prime have no imposed upper bound. Such an N would be an odd weird number. Indeed the proper divisor sum is N+6, so representing N would require representing 6 by its complementary subset. Its only divisors at most 6 are 1 and 3.

Earlier certificates force three primes above 211 and four above 97. Suppose at most three primes exceed 113. Exactly three then exceed 211, and every remaining prime is at most 113. At least one of those remaining primes exceeds 97. Write m=Brpq with 211<r<p<q. The new search covers precisely the part where the largest prime of B lies above 97 and at most 113. It includes every admissible product of the other small primes. [Earlier bound and exact small-core conditions](../three-large/README.md)

Write U for the upper bound on the index of a deficient 3ᵃB from the earlier proof. Necessarily U(1+1/r)³>2. After adjoining r, the same construction gives U′(1+1/p)²>2. The two implementations also use the earlier lower bound of ten primes for m and the established first-prime restrictions when there are exactly ten.

The Python search fixes r and p first. Put H=Brp, S=σ(H), X=3ᵃ and C=3S−4H≠0. A solution requires a deficient predecessor, so S−CX>0. The exact final quotient is

    q=(3SX−S−12)/(S−CX).

The positive denominator must divide K=3S²−C(S+12), since multiplying the numerator by C and adding 3S times the denominator gives K. For C>0, positivity bounds X by (S−1)/C. For C<0, K>0 and divisibility bounds X by (K−S)/(−C). The program checks every power of three in these ranges and every possible q>p by exact division.

The independent C++ computation selects the possible distinguished prime of B congruent to 2 modulo 3, then enumerates subsets of the ordinary primes. It applies the proved modulo-nine parity test when that distinguished prime belongs to B. It fixes X before checking p with the exact two-prime factorization. The primary checks 205 small products B in its cubic range and 19,228 extensions by r, testing 253,002,986 exact exponent choices. The independent computation checks 54,638,321 penultimate-prime trials. Both searches finished with zero integral last primes. [Independent factorization](../large-bases/README.md) · [Exact transcripts](results.txt)

Run the following from this directory with Python assertions enabled, a C++17 compiler, GMP and a 64-bit unsigned long. The searches write an alert for any candidate requiring a primality check.

    python -BI search.py 113
    g++ -std=c++17 -O3 -Wall -Wextra -Werror audit.cpp -lgmpxx -lgmp -o audit
    ./audit 113

Codex derived the denominator test, ran both searches and checked their scope for Pascal Wallisch.

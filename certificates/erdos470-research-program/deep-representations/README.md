# A semiperfect odd integer that needs over 17 trillion summands

Let N be the product of the 1,352 primes from 101 to 11,411 inclusive. It has 4,858 decimal digits, is primitive abundant, and is a sum of distinct proper divisors. Every such sum uses at least **17,358,147,325,181** terms. These are simultaneous assertions about this particular integer. Team Nonexistence’s work on compulsory divisor layers motivated this test. The director constructed the example, its omission certificate, the cardinality estimate and two arithmetic checks.

## Certifying semiperfectness

Write σ(N) for the sum of all divisors and E=σ(N)−2N. A set of distinct proper divisors summing to E certifies that its complement among all proper divisors sums to N. Let h be the product of the first 16 primes in N and order the remaining primes increasingly. Row j of the certificate lists distinct proper divisors of h, each multiplied by the product of the first j remaining primes. The terminal row uses their full product. Across different rows the outside prime factors distinguish the actual divisors. The 1,330 listed omissions sum to E by exact integer arithmetic. Checking the omitted sum requires only a multiplication and an addition at each row. Removing any prime from N gives a deficient integer. The divisor-sum product formula checks this for every prime separately. [Certificate](omissions.json) · [Independent decoder](audit.py)

## Bounding the length of every direct representation

Write the chosen divisors as N/b with distinct b>1 dividing N. Their reciprocals sum to one. Set X=350271203684545193. If m terms are used, comparison of each reciprocal with 1/X gives

    1 ≤ m/X + Σ_{1<b≤X, b|N} (1/b − 1/X).
    m ≥ X(2−A)+C−1,   A = Σ_{b≤X, b|N} 1/b,   C = #{b≤X : b|N}.

The count and the sum include 1. They can be bounded by short integer polynomials even though N has 2^1352 divisors. Use c=128, J=7460, so X^c ≤ 2^J < (X+1)^c and X^c < 2^J. For a prime p let w be the bit length of p^c minus one. Thus w<c log₂p<w+1. Every b≤X has sum of floor weights below J. Conversely, a set of primes with total ceiling weights at most J has product at most X. The coefficients of degrees 0 through J−1 in the product of (1+x^w/p) bound A from above. The coefficients of degrees 0 through J in the product of (1+x^(w+1)) bound C from below. The checker sums coefficients in those ranges. It uses the product of the processed primes as an exact common denominator at each step. Substituting the resulting bounds and rounding upward gives the stated integer.

The generator separately uses c=64 and J=3730, a sieve, the opposite order of prime processing, and reciprocal mass rounded upward at each step on the grid 10^−25. That calculation gives the slightly weaker bound 17,078,538,735,321. Both estimates exclude all direct representations with at most 17 trillion terms. A failed search for a short representation would give the wrong verdict on this example.

Run the following with Python 3.10 or later and assertions enabled. The first command regenerates the certificate. The second reconstructs all primes and decodes it independently.

    python -BI control.py
    python -BI audit.py

The generator and independent decoder agreed on the SHA-256 31ef9ede78a6d7a5c4085076182bdfc105ff8768e493b964d0ed67af3d4a3447. [Run outputs](verification.txt) · [Distribution of divisor weights at every rank](profile.md)

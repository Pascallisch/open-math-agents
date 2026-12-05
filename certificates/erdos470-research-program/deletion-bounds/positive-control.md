# A 149-digit primitive abundant square with a certified divisor representation

The literature scout constructed N by taking the product of the primes congruent to 2 modulo 3 from 5 through 353, omitting 251, adjoining 383, and squaring the product. It has 36 distinct prime divisors, and gcd(N,σ(N))=1. Each of the 36 integers N/p is deficient, so every proper divisor of N is deficient. Its own excess is positive.

The 277 entries in the certificate expand to distinct proper divisors of N whose sum is exactly σ(N)−2N. The complementary proper divisors therefore sum to N. This gives a positive control for an odd semiperfect square with primitive abundance and a coprime divisor sum.

The first column in each certificate row is a zero-based index along a chain of divisors of N/(5·11·17)². Starting at 1, multiply successively by each of the remaining 33 primes, twice apiece, in increasing order. Multiply the other entries in that row by the indexed chain value to obtain the actual omitted divisors. The director verified this expansion, every deletion inequality, and the full sum independently. An earlier 342225 example was contributed by Team Existence. [Full certificate](rough-primitive-square-omissions.tsv) · [Scout's generator](rough-primitive-squares.py) · [Generator output](rough-primitive-squares.txt) · [Independent verifier](check-rough-control.py)

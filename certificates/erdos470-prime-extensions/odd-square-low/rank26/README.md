# Bounding the last prime at 26 cofactor primes

Take an odd weird N=3ᵃ7ᵇt of excess σ(N)−2N=135, with a≥4, b≥2, gcd(t,21)=1, and exactly 26 distinct primes in t. Every exponent is even, and each cofactor prime is 109 or exceeds 135. Write them in increasing order. **The last prime is at most 2,755,394,625,025,666,122,489. The first four are necessarily 109, 137, 139 and 149.** These conclusions allow arbitrary exponents and sizes of N. Many supports with those first four primes remain open. [Previous rank and penultimate-prime bound](../rank25/README.md)

The exponent of 109 must be at least 22. The exponents of 7, 137, 139 and 149 must each be at least 10. To check this directly, for every excluded even exponent e examine S=1+p+⋯+pᵉ. The verification script exhibits a prime r dividing S with r=7 or (−30/r)=−1, or proves that the Jacobi symbol of −30 against S with its power of 3 removed is −1. The candidate's divisor sum is coprime to 7 and its unramified prime divisors must each have symbol +1. [Proof and verifiable small factors](../norm/README.md)

## Counting the 25-prime prefixes

Let p be the 25th prime, q the 26th, and L=(7/4)∏r/(r−1), over the first 25 primes r. The earlier rank proof gives p≤1141. Since numerator and denominator times two have opposite parity before reduction, L≠2. If L<2, the limiting indices must satisfy Lq/(q−1)>2. Thus an upper bound L=u/v yields q≤⌊(2v−1)/(2v−u)⌋. A prefix survives only if even the least prime after p meets this condition. Two enumerations found **4,807,852** such prefixes with L<2, with **126,712,613** choices of the full support. The largest resulting upper bound on q is **12,461,463**.

The C++ enumeration grows increasing prefixes. At 24 primes it finds all acceptable values of p as one interval because the product of the two next limiting indices decreases with p. It counts possible primes q with an independent prime-count sieve. The Python enumeration chooses p first and then fills its smaller primes in descending order. At every stage, filling the remaining positions with the smallest eligible primes bounds the largest attainable index. Both censuses agree on total counts, the maximal bound and its prefix.

For L>2 there are exactly 10,880 prefixes. The two independent exponent searches for cofactor rank 25 can also bound q for these prefixes. Write h for the actual preceding factor of N. It must be deficient. If its excess were nonnegative, appending even one new prime power would give excess at least σ(h)>135.

Each search fixes some exponents and lets the others range over all sufficiently large even exponents. For a remaining region, replace each free index by r/(r−1). If the resulting upper bound u/v is below two, record ⌊(2v−1)/(2v−u)⌋. The upper numerator is odd, so equality to two cannot arise. A region whose lower corner is already nondeficient cannot contain h. Restrictions on σ(N) also apply to σ(h), since σ(h) divides σ(N). In particular its 3-adic valuation is at most three, and 5, 7 and each of the 25 cofactor primes are forbidden divisors. These are precisely the necessary tests used in the two exponent searches. Every remaining deficient possibility therefore reaches a recorded bound. The largest bound over the 10,880 prefixes is 2,755,394,625,025,666,122,489. The two resulting tables agree on **each individual prefix**.

## The first four primes

If a particular prime r among the first four allowable primes is absent, keep its smaller allowable predecessors and exclude r. The 25 smallest allowable primes other than r have limiting index below two including the seed. This bounds the 26th prime as above. An increasing and a decreasing support enumeration, followed by different all-exponent searches, ruled out all four disjoint classes.

| First omitted prime | Largest-prime upper bound | Full supports ruled out |
|---:|---:|---:|
| 109 | 291 | 10 |
| 137 | 648 | 22,835 |
| 139 | 696 | 31,282 |
| 149 | 1,052 | 123,252 |
| Total | | **177,379** |

The 126,712,613 figure counts prospective supports in the L<2 census. The all-exponent exclusions in the table account for 177,379 of them. The support ledger records the remaining classes for subsequent work.

## Reproduction

Use Python 3.9+, a C++17 compiler and GMP. Run from this directory with Python assertions enabled.

    g++ -std=c++17 -O3 -Wall -Wextra -Werror prefixes.cpp -lgmpxx -lgmp -o prefixes
    ./prefixes
    python -BI census.py
    python -BI caps.py first
    python -BI caps.py second
    cmp caps-first.tsv caps-second.tsv
    python -BI omissions.py first 109 137 139 149
    python -BI omissions.py second 109 137 139 149

Codex derived and checked the bounds for Pascal Wallisch. [Counts, output and SHA-256 checks](results.txt)

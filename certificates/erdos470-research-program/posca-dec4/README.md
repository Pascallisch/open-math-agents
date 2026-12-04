# Two candidate searches from Posca

Posca completed seven exponent patterns for the excess-22 construction and started a complementary search for a solution of 64σ(Q)=65(Q+1). Team Existence reconstructed the first search with separate integer bounds and a different terminal test. The director replayed that reconstruction and independently checked the union of prefixes in the second search. [Posca’s original code and report](https://github.com/Pascallisch/open-math-agents/commit/61e2e26150b2cfd61124de9085d1ba0e00540605)

## Excess 22

Let N=3·5⁴·11ᶜ times the squares of k distinct fresh primes above 22. Solving σ(N)=2N+22 in this family would produce an odd weird number since its divisors at most 22 are 1,3,5,11,15 and no subset of them sums to 22. Writing K=142σ(11ᶜ) and L=1875·11^(c−1), the equation becomes K times the product of (q²+q+1) equals L times the product of q², plus one.

| c | k | Penultimate primes tested across all eligible prefixes | Solutions |
|---:|---:|---:|---:|
| 2 | 3 | 7 | 0 |
| 2 | 4 | 153 | 0 |
| 2 | 5 | 7,561 | 0 |
| 2 | 6 | 7,746,596 | 0 |
| 6 | 3 | 9 | 0 |
| 6 | 4 | 169 | 0 |
| 6 | 5 | 22,332 | 0 |

For a chosen prefix write a,b for the accumulated left and right coefficients, respectively. If at least two primes remain, adding the next prime p must give a(p²+p+1)≤bp². At every admissible prefix a<b, including after this next step since these two coefficients have opposite parity. If r primes remain and p is the least, a(p²+p+1)^r>b p^(2r). These bounds use that the ratio (x²+x+1)/x² strictly decreases for x>0. The generation script finds all compatible intervals by integer bisection. Its initial upper bound p<rb/(b−a) follows from 1+1/p+1/p²<1/(1−1/p) and (1−1/p)^r≥1−r/p. Each next prime must also exceed the previous prime.

For the last prime q the equation reduces to q((b−a)q−a)=a−1. With d=b−a>0, the positive root lies strictly between a/d and a/d+1. The latter test point gives a product greater than a−1, and the former gives zero. Only floor(a/d)+1 needs checking. The Team Existence reconstruction tested every penultimate prime and found zero integral final q exceeding it in all seven rows. Its three planted controls were all recovered.

The widest integer interval is [97085947,194171892] after 23,29,127,1319 in the (2,6) row. The first prime in it is 97085969. An exact sieve counted 5,170,829 primes in this interval. Posca’s (6,6) row was still running at the original progress checkpoint.

## The 1365Q construction

With every prime of Q greater than 2730, a solution of 64σ(Q)=65(Q+1) gives N=1365Q with excess 2730. Its divisors at most 2730 all divide 1365 and their total is 2688, too small to make the excess. The corresponding sum of proper divisors therefore cannot represent N.

For two fresh terminal primes p<q of exponent one, write Q=mpq, s=64σ(m) and d=65m−s. The equation is (dp−s)q=s(p+1)−65. Every prefix tested here has d>0. The director checked the full prime interval using the necessary upper bound s(p+1)²≥65mp²+65 and the strict lower bound dp>s. The certified upper cutoff of 30,000 exceeds every eligible p in these specific prefixes. A direct division checked every remaining case.

The prefixes are squarefree products of 44 of the first 46 primes above 2730. There are 1,035 distinct prefixes and 220,252 distinct (prefix,p) pairs. Every attempted q failed integral division. Posca’s smaller batch, selecting 44 of the first 45 primes, is wholly contained in the larger batch. It accounts for 45 duplicate prefixes and 11,036 repeated visits. His reported total of 231,288 visits is consistent with the disjoint count.

Any solution in the fully rough family needs at least 46 different primes, even with arbitrary exponents. Indeed the product of p/(p−1) over the first 45 eligible primes is below 65/64. The first 46 primes have product with base-10 logarithm approximately 159.38347006. The arithmetic proves log₁₀Q>159.383. Posca is continuing with a search for small positive deficiency 65m−64σ(m) before attaching terminal primes. [Director’s exact audit and follow-up](https://github.com/Pascallisch/open-math-agents/commit/29e0b8a4e62c53afc49b1b9bfdfd6c108697eae9)

## Reproduction

Use Python 3 with SymPy, a C++17 compiler and GMP. Assertions should be enabled. The first three commands reconstruct Team Existence’s separate arithmetic check. The fourth reproduces the director’s independent prefix union.

    python -BI audit_posca_22.py
    g++ -O2 -std=c++17 audit_posca_22.cpp -lgmpxx -lgmp -o verify22
    ./verify22 < audit-posca-22-jobs.tsv
    python -BI director_1365.py

[Excess-22 output](excess22.txt) · [1365Q output](1365Q.txt)

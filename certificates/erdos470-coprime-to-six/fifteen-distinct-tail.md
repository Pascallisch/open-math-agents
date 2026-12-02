# Four distinct primes after the eleven fixed factors

Suppose an odd weird number coprime to 3 has exactly fifteen prime factors counted with multiplicity. It must have excess 10 and be of the form

    n = Bpqru,   B = 5·7·11·13²·17·19·23·29·47·211,

where p, q, r and u are **four distinct primes** with 211 < p < q < r < u. The eleven-factor prefix is B = 139,013,220,150,805, with divisor sum 278,026,164,633,600. The existence of a completion by four distinct primes remains open. [Earlier prefix and excess checks](fifteen-prefixes.md)

The smallest remaining prime satisfies 1,008,563 ≤ p < 2,800,000. Together with distinctness this gives **n > 4.11 × 10⁴⁰**. The upper bound on p and the magnitude calculation are derived in the [distinct-prime range certificate](distinct-split.md).

The only other multiplicity patterns left by the preceding prefix result were Bpq²r and Bpqr² for p < q < r. The least possible p is 1,008,563. The earlier upper-range verifier excludes both patterns for p ≥ 1,300,000. This calculation covers every smaller admissible p, without a size cutoff on n. [Previous upper-range proof](fifteen-tail-prime.md) · [Upper-range verifier](check_mixed_range.py)

## Reproducing the calculation

Use Python 3.9 or later with assertions enabled, and GCC or Clang with unsigned 128-bit integers and a 64-bit GMP installation. The commands compile the two local programs, check all 59 eligible first primes below 1,010,000, and exhaust the adjacent interval up to 1,300,000. The supported medium interval can also be split at any integer endpoints. Each invocation includes its lower endpoint and excludes its upper endpoint.

    g++ -O3 -std=c++17 check_mixed_low.cpp -lgmpxx -lgmp -o check_mixed_low
    g++ -O3 -std=c++17 check_mixed_native.cpp -o check_mixed_native
    python3 check_mixed_factors.py
    ./check_mixed_native 1010000 1300000

| Range for the first prime | Eligible first primes | Exact checks |
| --- | ---: | --- |
| 1,008,563 ≤ p < 1,010,000 | 59 | 50 factorization certificates and 9 direct modular-sieve checks |
| 1,010,000 ≤ p < 1,300,000 | 11,337 | 6,078,297,273 middle-square divisions and 6,778,347,881 last-square equations |
| p ≥ 1,300,000 | Covered by the preceding calculation | The abundancy bound makes its range finite |

## Terminal equations

Every proper divisor of the putative number must be deficient by the earlier fourteen-factor exclusion. For fixed p, set a = Bp/5, s = σ(B)(p+1)/10, and d = a−s. Then d is positive. Writing the two other primes as t and u with t the squared prime, the excess equation is s(t²+t+1)(u+1) = a t²u+1. In particular gcd(a,s) = 1.

Write q for the smaller of these two primes and r for the larger. Deficiency of Bpq requires q > s/d. The two new prime powers multiply abundancy by less than (q/(q−1))², so d/(d+s) < 1−(1−1/q)² < 2/q. The verifier includes q through floor(2s/d)+2. All new primes exceed every prime divisor of B. If a prime divisor of B/5 divided σ(n), it would divide the excess 10, which is impossible. Thus gcd(p+1,B/5) = 1. For q occurring once we also need gcd(q+1,B/5) = 1, and for q occurring twice we need gcd(q²+q+1,B/5) = 1.

Set v = s(q+1) and e = dq−s. For Bpq²r the equation is (eq−s)r = vq+s−1. Deficiency of Bpq² requires eq−s > 0. The program tests divisibility and checks whether the quotient exceeds q. For Bpqr² the equation is (er−v)r = v−1. Deficiency of Bpqr gives er > v. Also er−v = (v−1)/r < e, so the only possible integer is r = floor(v/e)+1. The program tests it exactly. Both tests allow every integer r in range.

In the medium range q ≤ 1,409,228,410 < 2³¹ and s ≤ 36,143,401,402,368,000,000. With d < s these bounds give s(q²+q+1) < 2¹²⁶. The numerator and denominator for the middle-square computation therefore fit in unsigned 128-bit arithmetic. For the last square, er ≤ v+e and (er−v)r ≤ er ≤ v+e, which also fits. The q²+q+1 gcd test fits in 64 bits. The medium checker visited 9,948,077,657 eligible pairs (p,q) after sieving, with some pairs contributing to both tests.

## Fifty small first primes by factorization

For fixed p set F = dt²−s(t+1) and N = s(t²+t+1)−1. The excess equation is Fu = N, and deficiency of Bpt² gives F > 0. Set H = s(s+d) = sa. The identity dN−sF = H(t+1)−d implies H(t+1) ≡ d modulo F.

Put w = t+1, so F = dw²−(2d+s)w+d. Multiplying this polynomial by H² and substituting Hw ≡ d modulo F shows that F divides dC, where C = (H−d)²−sH. The verifier checks complete factorizations of C and d. For each factor below 10⁶ it uses trial division. For each larger prime it verifies that a supplied witness has order p−1, using recursively certified factors of p−1. The replay needs no factorization service.

For every positive divisor F of dC, the discriminant s²+4d(s+F) must be a square. Its square root must give an integer t = (s+√(s²+4d(s+F)))/(2d) exceeding p. The verifier then checks whether F divides N with u > p and u ≠ t. The 50 certificates eliminate 7,620 positive divisors entirely, over both possible orderings of the remaining primes.

## Nine small first primes by direct calculation

The Python driver constructs every prime in the first interval by trial division, applies the gcd condition, and checks that the 50 certified first primes and the nine below account for all 59. It invokes the direct checker for the entire q interval of each remaining first prime.

    1008659  1009361  1009369  1009439  1009531
    1009643  1009669  1009741  1009951

For each odd prime ℓ ≤ 71 and each nonzero residue of q modulo ℓ, the direct verifier tries every nonzero residue of r in the two terminal equations. Both q and r exceed 71. A periodic table for each group of small primes records which multiplicity patterns can occur. A segmented prime sieve intersects the tables with the primes in the q interval. All its sieving primes are smaller than the interval's lower endpoint. Each surviving pattern undergoes the exact terminal test. Here q < 2³⁸, s < 2⁶⁵, and e = dq−s ≤ s+2d < 3s. This puts eq, v and (er−v)r ≤ v+e within unsigned 128-bit range. The larger numerator vq+s−1 and its division by eq−s use GMP integer arithmetic.

Codex prepared this extension for Pascal Wallisch. It builds on the team's prior prefix and divisor-sum checks, Posca's squarefree investigations and Claude Duet's divisor-subset interval work.

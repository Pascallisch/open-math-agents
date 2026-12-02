# At least ten distinct primes for the 3-free odd excess-four construction

Suppose n is odd, 3 does not divide n, and σ(n)=2n+4. Then n has at least **ten distinct prime factors** and at least **twenty-one prime factors counted with multiplicity**. The search allows arbitrary prime powers and imposes no size cutoff on n.

Any such n is weird. Its proper divisors sum to n+4, and a subset summing to n would leave a complementary subset summing to 4. The only divisor of n at most 4 is 1. Conversely, if an odd weird number has excess four, 3 cannot divide it, since 1+3 would represent the excess. Thus the restriction applies to every odd weird number of excess four.

## Arithmetic structure

Since gcd(n,2n+4)=1, no prime of n divides σ(n). Also σ(n) is 2 modulo 4. Every odd prime raised to an even exponent has odd divisor sum. Every odd exponent gives an even divisor sum. Exactly one prime, denoted P, therefore has odd exponent a, and σ(Pᵃ) is 2 modulo 4. For P that is 3 modulo 4 the alternating sum for σ(Pᵃ) is 0 modulo 4. For P that is 1 modulo 4 the sum is a+1 modulo 4. Thus P≡a≡1 modulo 4.

If n were 2 modulo 3, a prime that is 2 modulo 3 would divide n to an odd exponent. Its divisor sum would be divisible by 3, contrary to σ(n)=2n+4≡2 modulo 3. Consequently n≡1 modulo 3 and its sole odd-exponent prime P is 1 modulo 3. We can write n=Pᵃs² with P≡1 modulo 12, a≡1 modulo 4, and P coprime to s. In particular, any factor of 5 occurs to an even exponent.

## Exhausting all exponents and primes

Choose prime bases in increasing order, starting at 5. Record which base is P, or that it still has to be chosen. At each existing prime base p, an unfixed exponent e can vary over the admissible positive integers of its parity, with the stronger condition e≡1 modulo 4 for P. We may skip the exponents for which a prime in the known support divides σ(pᵉ). A prime P with gcd(P+1,known support product)>1 is impossible, since P+1 divides σ(Pᵃ) for every odd a.

For a prefix m formed of full prime-power blocks, every proper extension to a solution requires σ(m)<2m when m>1. Indeed, multiplying a nondeficient m by a nontrivial coprime t raises the excess to at least 2m(σ(t)−t)>4. To evaluate possible exponents of m, keep each exponent either fixed or at least its current lower bound. Let R be the abundancy ratio σ(m)/m. A lower bound L uses all the smallest exponents in the box. An upper bound U replaces σ(pᵉ)/pᵉ by p/(p−1) on each unfixed coordinate. If L≥2, check the minimal corner for excess four. Any further increase raises excess above four: increasing the exponent of p by one changes the excess from E to pE+σ(m/pᵉ), and a nondeficient prefix must have another prime factor of size at least 5. If U<2, all points in this box are deficient and have R≤U. In other cases split one unfixed exponent into its current value or its next admissible value and higher. The verifier returns separate deficient upper bounds for the refined boxes.

This splitting terminates. The selected unfixed coordinate maximizes the relative gap between its current factor and its infinite bound. Along an infinite branch every never-fixed exponent would grow without bound. The limiting abundancy could not equal 2: the largest base p whose exponent grew without bound divides the numerator of the limiting product and does not divide its denominator, which is made of powers of other, fixed primes and factors q−1 for unbounded bases q≤p. Every p is odd. A limit strictly on either side of 2 resolves the box after finitely many splits. The same reasoning applies when splitting to narrow a final-prime interval. Each next admissible exponent exists in the unfixed coordinates: for an ordinary prime choose e+1 to be an arbitrarily large odd prime; for P choose e+1 twice such a prime. The geometric sum at an ordinary base, or the residual odd-prime sum in the square of P after factoring out P+1, is then coprime to every known support prime by the multiplicative-order criterion.

If at most r further distinct primes remain, a candidate next base q must satisfy U·(q/(q−1))ʳ>2. This gives a finite interval for q since the deficient boxes give U<2. When just one block qᵇ remains, use the excess equation for a sharper sieve. Put D=2m−σ(m)>0, h=σ(m)/D. If b=1 then q=h−4/D. If b≥2, then h<q<h+1: the excess after just q must be negative because the next step already adds σ(m)>4, while positive final excess implies q<2m/D. On the exponent box, h lies between L/(2−L) and U/(2−U). The program subdivides until an interval of at most 81 integers covers every possible q. Each candidate base in the union is tested with all admissible exponents. The width parameter only controls the amount of subdivision.

## Reproduce

Run with Python 3.9 or later and assertions enabled.

    python3 -IB check_excess_four.py 9

The search checked 1,631,428 exponent boxes. There were 2,973 eight-base prefixes and 75,306 final support/Euler-prime choices. The largest ninth prime tested was 1,170,557,413. All branches closed without a solution. Counts for shorter terminal lengths are included in the printed table. The seven-base cases can also be checked directly: only supports 5·7·11·13·17·19·q, with q among 23, 29, 31 and 37, have a saturated abundancy ratio above 2. The only possible Euler primes are 13 or 37, and their successors are divisible by 7 and 19 respectively, contradicting gcd(n,σ(n))=1.

A separate C++ verifier leaves the gcd filtering until an exponent is fixed, splits according to binary digit counts, and uses a coarser last-prime bound and different interval width. It checked 86,898 terminal Euler choices in 4,705,128 exponent boxes, again finding no solution. The arithmetic uses GMP integers and rationals. All trial primality divisions are deterministic. Reproduce the independent result with C++17 and the GMP development libraries installed.

    g++ -O3 -std=c++17 replay_four.cpp -lgmpxx -lgmp -o /tmp/erdos470-excess-four-replay
    /tmp/erdos470-excess-four-replay 9

## Omitting one more small prime

Running the same two checks with a specified base excluded gives stronger necessary conditions. If 5 is missing, at least 16 distinct primes are required. If 7 is missing, at least 12 are required. If 11 is missing, at least 11 are required. In particular any candidate with exactly ten distinct prime factors must be divisible by 5, 7, and 11. For ten distinct primes, 11 must have even exponent because it is 11 modulo 12. Exponent 2 would put 7 into σ(n) via σ(11²)=133. Exponent 4 would put 5 into σ(n) because 11≡1 modulo 5. Since gcd(n,σ(n))=1, the exponent is at least 6. There are therefore at least 23 total prime factors when exactly ten are distinct. Eleven or more distinct primes give at least 21 factors from the Euler shape alone. These bounds, like the unrestricted bound, allow every positive exponent. For reproduction use the following arguments to the Python and C++ verifiers respectively.

| Omitted prime | Python arguments | C++ arguments | C++ exponent boxes |
| --- | --- | --- | --- |
| 5 | `15 --omit 5` | `15 5` | 757 |
| 7 | `11 --omit 7` | `11 7` | 297 |
| 11 | `10 --omit 11` | `10 11` | 137,824 |

Codex prepared this separate witness search for Pascal Wallisch. Its conclusions concern excess four. [Erdős 470(i)](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i)

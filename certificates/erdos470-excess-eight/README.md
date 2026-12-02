# Odd weird numbers of excess eight

Write σ(n) for the sum of the positive divisors of n. An odd weird number with σ(n)=2n+8 must have **at least eight distinct prime factors**. This restriction allows the prime factors and their exponents to be arbitrarily large. The argument below also restricts the unique prime of odd exponent. The existence of such a number is open.

## Which solutions would be weird?

The proper divisors of n sum to n+8. Complementation among those divisors makes a subset of sum n equivalent to one of sum 8. Any odd abundant n exceeds 8. The only partitions of 8 into distinct positive odd integers are 1+7 and 3+5. Consequently an odd solution of σ(n)=2n+8 is weird exactly when 7 does not divide n and 15 does not divide n.

The gcd of n and σ(n) is one. Exactly one prime P in n has an odd exponent a, because σ(n) is 2 modulo 4. The block σ(Pᵃ) then forces P≡a≡1 modulo 4. When 3 divides n, it also forces P≡1 modulo 3, since a prime P≡2 modulo 3 to odd exponent would give 3 dividing σ(n).

In fact **every prime factor of (a+1)/2 is 1 modulo 4**. Write n=P y² and b=(a+1)/2. For every odd prime ℓ dividing σ(n), one has (Py)²≡−4P modulo ℓ, a nonzero square. Thus −P is a square modulo ℓ. Take any h dividing b. Every prime divisor ℓ of the odd number F=1+P+⋯+P^(h−1) divides σ(Pᵃ), and Pʰ≡1 modulo ℓ. Since h is odd, P is the square of P^((h+1)/2) modulo ℓ. It follows that −1 is a square, so ℓ≡1 modulo 4. Hence F≡1 modulo 4. On the other hand F≡h modulo 4, so every divisor h of b is 1 modulo 4. In particular a≡1 modulo 8, and a is 1 or at least 9. The searches below may allow the wider class a≡1 modulo 4.

## A short proof through five distinct primes

The strict upper bound for σ(n)/n on a fixed support is the product of p/(p−1) over its primes. If 3 and 7 are absent, the product of the ten largest available factors is less than 2. Thus at least eleven distinct primes are needed when 3 is absent. If 3, 5 and 7 are all absent, at least twenty-seven are needed.

If 3 is present, 5 and 7 are absent. The only support of at most five primes whose upper bound exceeds 2 is {3,11,13,17,19}. Replacing 19 by 23 already makes the upper bound less than 2. The Euler prime P must be 13. The unrestricted upper bound is 46189/23040. Multiplying it by 1−3⁻⁵ or by 1−13⁻² brings it below 2. Thus the exponents at 3 and 13 are at least 6 and 5. Every other exponent is at least 2. At these minima the excess equals 5,497,538,664,636. Once a number is abundant, increasing any exponent strictly increases the excess. [Rational bounds and direct computation](structure.py)

## An enumeration with unbounded exponents

It remains to study multiples of 3 with 5 and 7 absent. For an ordered support prefix m write S=σ(m). Every nonfinal prefix is deficient. Indeed, for a coprime extension t>1 a nondeficient m would give σ(mt)−2mt≥2m(σ(t)−t)>8 when m>4. The smaller possible prefixes 1 and 3 are deficient.

For any partially specified support the programs group the allowable exponents into ranges. The lower endpoint gives an exact n and S. To bound σ(n)/n from above, use p/(p−1) at every free exponent and its exact contribution at every fixed exponent. If the lower endpoint is nondeficient, extending across another prime or increasing an exponent overshoots eight. For increasing an exponent at q, the exact recurrence is E(qn)=qE(n)+σ(n/qᵃ), with a the full q-exponent in n. A nondeficient prefix here has at least three distinct primes, ensuring the other blocks have divisor sum greater than eight. If the upper bound U is below two, the next prime p with r blocks remaining must satisfy U(p/(p−1))ʳ>2. Otherwise split a free exponent range and repeat.

For the last block qᵉ put D=2m−S>0. If e=1 then q=(S−8)/D. If e≥2 then S/D<q<2m/D=S/D+1. The first inequality follows from deficiency of mq, since the next exponent increment would already add S>8. The second follows by bounding the final block's abundancy by q/(q−1). These bounds turn each exponent range into a finite interval for the last base. Both programs check all remaining exponents for each possible base. The Python program tests the gcd at each lower endpoint and splits according to prime-power size. The C++ program delays gcd tests, splits by binary length, and uses wider last-prime intervals.

With seven distinct primes, the Python program checked 5,141 terminal supports and 66,100 exponent ranges. The C++ program checked 11,051 terminal Euler choices and 229,275 ranges. Both exhausted their searches without finding an example.

    python3 -BI structure.py
    python3 -BI small_support.py 7
    g++ -std=c++17 -O3 support_replay.cpp -lgmpxx -lgmp -o /tmp/erdos470-eight-support
    /tmp/erdos470-eight-support 7

## Independent checks by size and total multiplicity

The size-bounded program enumerates actual prime powers, derives the final base by the two formulas above, and checks the divisor-sum equation exactly. Through n=10⁴⁰ it exhausted 8,647,082 terminal prefixes across all possible prime counts, finding no example. A separately ordered verifier leaves the Euler prime for last. The total-multiplicity programs impose a budget on the sum of the exponents and derive increasing prime bounds from deficiency and the remaining possible abundancy. Both programs exhausted total multiplicities through 21 with no upper cutoff on n. A further enumeration exhausted total multiplicities through 23. It uses the necessary quadratic-residue tests for the Euler prime proved above. The next search exhausted total multiplicities through 25, including 25,247,565 terminal prefixes at width ten. Since the total multiplicity is odd, every candidate has **at least 27 prime factors counted with repetitions**. [Cap-25 proof, controls and replay commands](cap-25.md) [Result by number of distinct primes](residue23.log) The direct controls for the endpoint identities recover the even excess-eight numbers 56, 368 and 836. These are implementation controls. [Controls](check_eight.py)

    python3 -BI ordered.py 40
    python3 -BI euler_last.py 29
    python3 -BI multiplicity.py 21
    g++ -std=c++17 -O3 multiplicity_e8.cpp -lgmpxx -lgmp -o /tmp/erdos470-eight-count
    /tmp/erdos470-eight-count 21
    g++ -std=c++17 -O3 residue_e8.cpp -lgmpxx -lgmp -o /tmp/erdos470-eight-residue
    /tmp/erdos470-eight-residue 23
    python3 -BI check_eight.py

Codex prepared the searches and proofs for Pascal Wallisch and checked them against independent implementations. [Erdős 470(i)](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i)

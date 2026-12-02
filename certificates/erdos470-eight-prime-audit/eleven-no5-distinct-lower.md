# The eighth prime in the 5-free eleven-factor case is at most 169,991

For any 5-free odd weird number n with eleven prime factors counted with multiplicity, the seven smallest primes are 3, 7, 11, 17, 19, 23 and 29. The eighth prime p lies in [105667, 169991]. All eleven factors are distinct, and n > 4.9707 × 10³⁰. This computation excludes every p in [170000, 219999]. The earlier product sieve covers the remaining larger p. [Prefix and excess](eleven-no5.md) · [Multiplicity reduction](eleven-no5-mixed.md) · [Earlier four-prime sieve](eleven-no5-distinct.md)

There are 5,418 primes in the remaining first-prime interval [105667,169991]. The equation requires gcd(p+1,16,588,957)=1, since any common prime would divide both terms on the left of the excess equation and therefore divide 1. This leaves **3,321 first primes**. The other three primes still need to satisfy the exact equation. The count can be reproduced in this directory using the standard-library sieve:

    python3 -B -c 'from check_eleven_distinct import prime_list, gcd; print(sum(1 for p in prime_list(169991) if p >= 105667 and gcd(p+1, 16588957) == 1))'

## Completing a pair of initial primes

Set M = 49,766,871 and S = σ(M) = 99,532,800. Write n = Mpqrs, with p < q < r < s. The verifier reuses the earlier finite p,q enumeration. For each pair set

    a = Mpq/3,       b = S(p+1)(q+1)/6,       d = a−b > 0.

The excess equation σ(n)−2n = 6 becomes

    a rs + 1 = b(r+1)(s+1),       (dr−b)s = b(r+1)−1.

Any solution has gcd(b,d) = 1 and r > b/d. Both final primes are odd, so (r+1)(s+1) is divisible by 4. Since a is odd, gcd(a,4b) = 1 whenever gcd(b,d) = 1. Thus u = rs lies in the residue −a⁻¹ modulo 4b. This argument allows the successor integers to share prime factors, including 3.

Put t = floor(floor(b/d)/floor(√d)). The following three procedures each cover every possible r,s in their assigned cases. The thresholds control running time.

1. For t ≤ 10 use the earlier exact product sieve. It directly tests the first integer above b/d when this could be an odd prime, then bounds rs using the minimum remaining r. [Derivation](eleven-no5-distinct.md#checking-the-final-two-primes)
2. For 10 < t ≤ 2500 set l = max(q, floor(b/d))+1 and h = l+t. Test each odd integer r in [l,h) by direct division in the equation for s. For the remaining values r,s ≥ h the inequality (r−h)(s−h) ≥ 0 gives r+s ≤ h+u/h. Substitution into du = b(r+s+1)−1 yields the complete interval

       h² ≤ u ≤ floor(h[b(h+1)−1]/[dh−b]).

   For every u in its required residue modulo 4b, recover r+s = (du+1)/b−1. The sum and product determine r,s by an exact discriminant and parity test.
3. For t > 2500 use the factorization identity

       (dr−b)(ds−b) = b(b+d)−d.

   Both factors are positive, and the smaller lies strictly below the square root of the right side. The verifier factors the right side, proves primality of each factor with FLINT's `fmpz_is_prime` through python-flint, and multiplies the factors back. It lists every positive divisor x, tests whether r = (x+b)/d and s = ((b(b+d)−d)/x+b)/d are integers, and checks parity and order. A positive control with b = 62, d = 23 and q = 3 recovers the pair r = 5, s = 7.

In every branch, any resulting ordered odd pair is checked against the original equation, and primality is tested for each final factor. The search found no such integer pair.

## Reproduction

Use Python 3.10 or later with python-flint 0.9.0 installed in the Python environment. From the certificate directory run

    python3 -B -I check_eleven_distinct_lower.py
    python3 -B -I check_eleven_distinct_lower.py 188000 189999
    python3 -B -I check_eleven_distinct_lower.py 180000 187999
    python3 -B -I check_eleven_distinct_lower.py 170000 179999

Two optional integer arguments select an inclusive subinterval. The first command covers [190000, 219999], which contains 2,448 first primes, of which 1,517 passed the prefix gcd test. Across 31,100,282 initial prime pairs, the earlier routine tested 7,518,296 nearest odd values and 9,890,412 products. The intermediate procedure covered 660,931 pairs by testing 34,645,338 odd offsets and 17,403,986 products. The factorization procedure covered the remaining difficult cases with 15,987 complete factorizations and 233,376 positive divisors.

The second command covers the adjacent interval [188000, 189999]. Among 168 first primes, 103 passed the prefix gcd test, leaving 2,312,158 initial prime pairs. The earlier routine tested 554,788 nearest odd values and 847,805 products. The intermediate procedure covered 65,354 pairs, testing 3,640,390 odd offsets and 1,828,319 products. The last 1,763 factorizations produced 25,272 positive divisors to check.

The third command covers [180000, 187999]. Among its 660 first primes, 398 passed the gcd test. The verifier considered 9,224,574 initial prime pairs. The earlier routine tested 2,209,533 nearest odd values and 3,529,197 candidate products. The intermediate procedure covered 268,427 pairs by testing 15,064,103 odd offsets and 7,565,467 products. The 7,282 complete factorizations yielded 104,072 divisors to test, bringing the cumulative search to 118,797,612 prime pairs.

The fourth command covers [170000, 179999]. It checked 845 first primes, including 522 admissible first primes, and 12,947,242 prime pairs. The earlier routine tested 3,088,573 nearest odd values and 5,340,032 candidate products. The intermediate procedure checked 403,834 pairs with 22,555,822 direct odd values and 11,328,594 products. For the remaining difficult cases it inspected 155,560 divisors from 10,712 complete factorizations. Across the four intervals and the earlier upper interval, the search tested 131,744,854 initial prime pairs without finding an ordered odd completion.

For the size bound, set A = (942 + 6/105667⁴)/S and x = 1/p. The prime reciprocal bound gives M/n ≤ x(A−x)³/27. This expression decreases for x > A/4 up to A, and x > 1/170000 > A/4. The floor of 27M/[(1/170000)(A−1/170000)³] is 4,970,794,271,541,042,861,461,308,830,643. [Reciprocal bound derivation](eleven-no5-distinct.md#lower-bound-for-n)

Codex prepared this extension for Pascal Wallisch using the team's prefix reduction and pair sieves. [Eleven-factor results and contributor credits](ELEVEN.md)

# The eighth prime in the 5-free eleven-factor case is at most 159,937

For any 5-free odd weird number n with eleven prime factors counted with multiplicity, the seven smallest primes are 3, 7, 11, 17, 19, 23 and 29. The eighth prime p lies in [105667, 159937]. All eleven factors are distinct, and n > 6.4867 × 10³⁰. This computation excludes every p in [160000, 219999]. The earlier product sieve covers the remaining larger p. [Prefix and excess](eleven-no5.md) · [Multiplicity reduction](eleven-no5-mixed.md) · [Earlier four-prime sieve](eleven-no5-distinct.md)

There are 4,604 primes in [105667,159999]. The equation requires gcd(p+1,16,588,957)=1, since a common prime would divide both terms on its left and could not divide 1. This leaves **2,821 possible first primes**. The largest is 159,937. The remaining two larger primes, 159,977 and 159,979, fail the gcd test at 7 and 19 respectively. The verifier reproduces these counts for [160000,169999]. They can also be checked directly with the standard library from this directory.

    python3 -B -c 'from check_eleven_distinct import prime_list, gcd; ps = [p for p in prime_list(159999) if p >= 105667]; eligible = [p for p in ps if gcd(p+1, 16588957) == 1]; print(len(ps), len(eligible), eligible[-1])'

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
    python3 -B -I check_eleven_distinct_lower.py 160000 169999

Two optional integer arguments select an inclusive subinterval. The first command covers [190000, 219999], which contains 2,448 first primes, of which 1,517 passed the prefix gcd test. Across 31,100,282 initial prime pairs, the earlier routine tested 7,518,296 nearest odd values and 9,890,412 products. The intermediate procedure covered 660,931 pairs by testing 34,645,338 odd offsets and 17,403,986 products. The factorization procedure covered the remaining difficult cases with 15,987 complete factorizations and 233,376 positive divisors.

The second command covers the adjacent interval [188000, 189999]. Among 168 first primes, 103 passed the prefix gcd test, leaving 2,312,158 initial prime pairs. The earlier routine tested 554,788 nearest odd values and 847,805 products. The intermediate procedure covered 65,354 pairs, testing 3,640,390 odd offsets and 1,828,319 products. The last 1,763 factorizations produced 25,272 positive divisors to check.

The third command covers [180000, 187999]. Among its 660 first primes, 398 passed the gcd test. The verifier considered 9,224,574 initial prime pairs. The earlier routine tested 2,209,533 nearest odd values and 3,529,197 candidate products. The intermediate procedure covered 268,427 pairs by testing 15,064,103 odd offsets and 7,565,467 products. The 7,282 complete factorizations yielded 104,072 divisors to test, bringing the cumulative search to 118,797,612 prime pairs.

The fourth command covers [170000, 179999]. It checked 845 first primes, including 522 admissible first primes, and 12,947,242 prime pairs. The earlier routine tested 3,088,573 nearest odd values and 5,340,032 candidate products. The intermediate procedure checked 403,834 pairs with 22,555,822 direct odd values and 11,328,594 products. For the remaining difficult cases it inspected 155,560 divisors from 10,712 complete factorizations. Across the four intervals and the earlier upper interval, the search tested 131,744,854 initial prime pairs without finding an ordered odd completion.

The fifth command covers [160000, 169999]. Out of 814 first primes, 500 passed the initial gcd test. Across 13,567,046 prime pairs the earlier routine tested 3,222,783 nearest odd values and 6,288,893 candidate products. The intermediate procedure checked 464,035 pairs with 25,753,463 direct odd values and 12,934,205 products. The remaining 12,348 complete factorizations produced 183,460 divisors to check. No ordered odd completion survived. With the preceding intervals, the search has covered 145,311,900 initial prime pairs.

For the size bound, set A = (942 + 6/105667⁴)/S and x = 1/p. The prime reciprocal bound gives M/n < x(A−x)³/27. The inequality is strict because the other three reciprocals are distinct. The right side decreases for A/4 < x < A, and x ≥ 1/159937 > A/4. The floor of 27M/[(1/159937)(A−1/159937)³] is 6,486,730,485,476,421,139,121,977,615,090. [Reciprocal bound derivation](eleven-no5-distinct.md#lower-bound-for-n)

Codex prepared this extension for Pascal Wallisch using the team's prefix reduction and pair sieves. [Eleven-factor results and contributor credits](ELEVEN.md)

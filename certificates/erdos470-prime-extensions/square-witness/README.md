# Direct witness search on 9,487 odd-square cores

Two exact searches evaluated 9,487 distinct deficient squares m at 9,899 specified (m,E) inputs with E in {5,15,23,45,135}. For each input they exhausted all completions m pᶜ qᵇ by two larger odd primes p<q. Both exponents range over every positive integer. **No integral candidate survived.** The selected completions range from 6 through 101 distinct prime factors. These are different input cores from the preceding 3,489-core search. [Two-power completion proof](../two-arbitrary/README.md)

| Excess | Selected cores | Largest total prime count in this row |
|---:|---:|---:|
| 5 | 501 | 16 |
| 15 | 680 | 12 |
| 23 | 685 | 16 |
| 45 | 633 | 22 |
| 135 | 7,400 | 101 |

Start with 3ᵃ7ᵇ, taking a from {4,6,8,10,12,16,20,28} and b from {2,4,6,8,10,14,18,26}. In increasing order, use the first compatible exponent from one of the menus (2), (2,4,6), or (4,2,6). Start at 11 with 0, 1 or 3 initial primes skipped. Enforce the low-gap restrictions, continued deficiency and gcd(2m,σ(m)) dividing E after each extension. Retain only prefixes with at least two further prime factors, largest prime above E, and 4m≤12,000(2m−σ(m)). For these cores the necessary full interval for the penultimate prime fits below 12,000. The earlier exponent menus choose inputs. They impose no exponent bound on the two new primes.

The independent verifier reconstructed the prime powers and divisor sum for every core, confirmed deficiency and directly checked that E was missing from the subsets of its actual small divisors. Neither of the new primes can help represent E, since both exceed it. Thus a genuine prime solution would be odd weird. The manifest SHA-256 is 96d9e9b3e0d25d61a5df6082b3779790db3dadd8c9e04d3b98971d336de400aa.

Both programs checked 157,791 (core, first prime) choices. The primary program checked 3,216,468 prime-power prefix and excess combinations. The independent program made 1,554,569 tests for single final primes, 3,163,531 for repeated final primes, and used direct two-exponent boxes at 4,195 first-prime choices. [Output](results.txt)

From a scratch checkout containing the sibling proof directories, run

    python -BI search.py
    python -BI verify.py

The first command generates the exact manifest. The second independently checks its digest and arithmetic. Codex performed the searches for Pascal Wallisch. [Structural restrictions on the five odd excesses](../odd-square-low/README.md)

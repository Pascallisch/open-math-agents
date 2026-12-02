# An odd primitive abundant number absent from the Akron archive

The integer

$$n=3^2\cdot5\cdot7\cdot107\cdot3761\cdot3767=477{,}521{,}890{,}335$$

is odd and has six distinct prime factors. It is primitive abundant and semiperfect. It is absent from the published Akron ZIP. This establishes that the ZIP omits some odd primitive abundant numbers in the six-prime class.

Its 96 divisors sum to 955,296,156,672, giving an excess of 252,376,002. Every maximal proper divisor has positive deficiency, as shown below. Every other proper divisor divides a maximal proper divisor and has smaller abundancy ratio. This proves primitivity.

| Removed prime factor | Maximal proper divisor | Deficiency |
| ---: | ---: | ---: |
| 3 | 159,173,963,445 | 24,410,647,914 |
| 5 | 95,504,378,067 | 31,792,730,022 |
| 7 | 68,217,412,905 | 17,022,806,226 |
| 107 | 4,462,821,405 | 80,308,026 |
| 3,761 | 126,966,735 | 414 |
| 3,767 | 126,764,505 | 306 |

The following distinct proper divisors sum to the excess. Taking the complementary proper divisors gives a sum of $n$.

```text
212515305 + 25393347 + 14167687 + 237321 + 56505 + 2247 + 1605 + 749
+ 535 + 315 + 107 + 105 + 63 + 45 + 35 + 15 + 7 + 5 + 3 + 1
= 252376002
```

The streaming archive verifier checks that every header contains a list of fixed primes with at most one variable prime, q, in the final position. An independent membership test also allows q in any position, permits all permutations of the six prime bases and uses the printed interval without imposing the archive's prime-order convention. Any factorization of this integer must explicitly contain at least one of 3761 and 3767, since only one prime can be variable. The test scans the full verified data stream for both literal prime tokens, reconstructs every matching header, and tests its interval and exponent vectors. The scan found 22,384 headers containing at least one of those two primes. Zero headers had six fields with fixed primes drawn from the required factorization. A second scan using ripgrep checked all the same matching headers against the file at their byte offsets. [Membership counts and arithmetic](omission-result.json)

Run the independent test on the uncompressed archive described in the [project note](README.md).

    python3 -IB archive_omission.py --self-test
    python3 -IB archive_omission.py records.txt > reproduced-omission.json
    cmp omission-result.json reproduced-omission.json

The self-test includes a reordered factorization with q in an interior position, incorrect exponent vectors, an interval excluding the required prime and a repeated fixed factor. The arithmetic check enumerates all divisors directly and checks each member of the excess subset. Codex found this example by independently enumerating primitive abundant numbers with six distinct prime factors and bounded total prime multiplicity.

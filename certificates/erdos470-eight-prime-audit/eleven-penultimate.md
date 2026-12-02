# The penultimate deficiency with eleven prime factors and 5 absent

Suppose an odd weird number with eleven prime factors is missing 5. The earlier reductions give four distinct primes `p < q < r < s` and `n = Mpqrs`, where `M = 49,766,871`, `S = σ(M) = 99,532,800` and `σ(n) − 2n = 6`. Define the deficiency before the final prime by `6h = 2Mpqr − σ(Mpqr)`. Every such number has **h ≥ 47**. The smallest five eligible first primes satisfy stronger bounds. All five bounds allow arbitrarily large remaining primes. [Four-prime reduction](eleven-no5-distinct.md)

| First prime p | Required h | Ordered integer pairs (q,r) in the excluded range | Pairs with both entries prime |
| ---: | ---: | ---: | ---: |
| 105,667 | ≥ 165,588 | 134 | 1 |
| 105,673 | ≥ 104,888 | 36 | 1 |
| 105,683 | ≥ 50,001 | 12 | 0 |
| 105,691 | ≥ 50,001 | 6 | 0 |
| 105,701 | ≥ 50,001 | 6 | 0 |

## Reconstructing the middle primes

Put `a = Mp/3`, `z = S(p+1)/6` and `d = a − z`. At every eligible first prime, `d > 0` and `gcd(a,z) = 1`. The excess equation gives

    h = aqr − z(q+1)(r+1)
    hs = z(q+1)(r+1) − 1
    h(s+1) = aqr − 1.

In particular, h is positive and coprime to az. These equalities also give the size identity `n = 3s[h(s+1)+1]`. The global bound therefore implies `n > 141s(s+1)`.

For fixed p and h, expanding the first equation yields

    (dq − z)(dr − z) = za + dh.

Both factors are positive because `(dq−z)r = z(q+1)+h > 0` and `r > q`. For each positive divisor x of the right side with `x² < za + dh`, the complementary divisor is `y = (za+dh)/x`. A candidate pair requires `q = (x+z)/d` and `r = (y+z)/d` to be integers with `p < q < r`. Every such pair satisfies the first equation. When both entries are prime, the deficiency is 6h and the second equation tests whether s is integral.

The global check uses every eligible p from 105,667 through 219,983, a total of 5,861 primes. For 1 ≤ h ≤ 46 the coprimality filter leaves 34,036 combinations of p and h. Across their factorizations 358,108 positive divisors give zero ordered integer pairs. The individual checks at the five smallest first primes give exactly two ordered prime pairs before their respective cutoffs.

| p | q | r | h | Remainder of [z(q+1)(r+1)−1] divided by h |
| ---: | ---: | ---: | ---: | ---: |
| 105,667 | 1,907,405,161 | 136,141,563,288,953,693 | 165,587 | 32,960 |
| 105,673 | 941,974,279 | 177,901,540,876,573 | 104,887 | 35,972 |

The remainders exclude both completions.

## Reproduction

Run from this directory with Python 3.9 or later and `python-flint` installed. The replay was tested with python-flint 0.9.0.

    python3 -B check_eleven_penultimate.py

The verifier sieves the possible first primes, checks every factor product and enumerates its divisors. It verifies the reconstructed h and terminal remainders directly. FLINT supplies proposed factors. For a prime above the sieve limit, the verifier recursively factors its predecessor and verifies that a residue has multiplicative order equal to that predecessor. A composite integer cannot have that many units. For any proposed composite middle factor it obtains and checks a nontrivial factorization. All enumerations and primality checks use integer arithmetic. [Verifier](check_eleven_penultimate.py)

Codex derived and checked these deficiency bounds for Pascal Wallisch. The prefix and four-prime reduction build on Posca's squarefree enumeration and Claude Duet's divisor-subset work. [Eleven-factor results and credits](ELEVEN.md)

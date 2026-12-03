# Twelve-prime witness search with a fixed seven-prime divisor

Let `M = 49,766,871 = 3·7·11·17·19·23·29`. There is no solution to `σ(n) = 2n + 6` of the form `n = Mabcde` with five further primes `a < b < c < d < e` and **420,000 ≤ a < 519,000**. Two computations checked 4,659 possible first primes and the same 16,730,047 ordered initial pairs. The equations bound the remaining four primes for every starting prime in this interval.

A solution in this family would be an odd weird number. The proper divisors sum to `n+6`. If some of them summed to `n`, their complement would sum to 6. The only divisors at most 6 are 1 and 3. The general existence question remains open. [Original family, complement argument and first-prime bounds](../README.md)

## Bounding a product of three primes

Write `A = 16,588,800`, `B = 16,588,957`, `U = cde`, `W = (c+1)(d+1)(e+1)`, `h = A(a+1)(b+1)` and `g = Bab`. Multiplicativity gives `hW = gU+1`. Every possible prime successor is coprime to `B`, and `gcd(g,h) = 1`. The decreasing ratio `(x+1)/x` gives the necessary bounds `A(a+1)^5 > Ba^5` and `h(b+1)^3 > gb^3`. Already at `a = 420,000`, four primes at least 600,000 have too small a ratio for abundance. Both programs check the endpoint inequalities with integers.

For any common lower bound `L` on the three remaining primes,

    (L+1)(xy/L+1) − (x+1)(y+1) = (x−L)(y−L)/L ≥ 0     for x,y ≥ L.

Applying this twice gives `W ≤ (L+1)²(U/L²+1)`. If `gL² > h(L+1)²`, then

    U < h L²(L+1)² / [gL² − h(L+1)²].

Also `(g−h)U = h(cd+ce+de+c+d+e+1)−1 > 3hU^(2/3)`, so `U > (3h/(g−h))³`. Since all three successors are even, `gU ≡ −1 (mod 8h)`. The product search intersects this progression with the bounds above and factors each surviving product after removing any with a known prime factor below the allowed range. It verifies the reconstruction, the primality of the factors and the original equation.

For a prefix close to the boundary `gL² = h(L+1)²`, the program uses a larger `L` and enumerates each eligible `c` between `b` and that floor separately. With `H = h(c+1)` and `G = gc`, the last two primes satisfy `H(d+1)(e+1) = Gde+1`. Necessarily `d > H/(G−H)`, since `((G−H)d−H)e = H(d+1)−1 > 0`. Taking `L₀ = max(c+1, ⌊H/(G−H)⌋+1)` gives

    de < H L₀(L₀+1) / [(G−H)L₀−H],       Gde ≡ −1 (mod 4H).

Each admissible product fixes the sum `d+e`, so an integer discriminant test recovers the two factors. The equivalent identity `((G−H)d−H)((G−H)e−H) = HG−(G−H)` is available when the progression is long.

## Independent check

The second implementation uses the successor product `W/8 ≡ (8h)⁻¹ (mod g)`. It bounds each factor separately using abundance and the ordering. For a floor `b` with positive denominators, its strict upper bounds are

    c < h(3b²+3b+1) / [(g−h)b²],
    d < h(b+1)(2b+1) / [(gb−h(b+1))b],
    e < h(b+1)² / [gb²−h(b+1)²].

These follow by replacing respectively three, two or one of the remaining prime ratios by the largest value permitted by the ordering. For each successor product the checker recovers `U`, tries each possible prime divisor `c` and tests the quadratic for `d,e`. In the lower interval it chooses its split independently by requiring that its upper bound for the largest prime be at most 50 times the common floor. It checks the remaining small third primes by enumerating `(d+1)(e+1)/4` modulo `G`. Both implementations recover planted positive examples, including an example in the separately enumerated third-prime interval.

| First new prime, upper endpoint excluded | Eligible first primes | Initial pairs | Product search, three-prime products | Independent check, three-prime products | Solutions |
|---|---:|---:|---:|---:|---:|
| 420,000 to 423,000 | 133 | 888,433 | 21,114 | 38,206 | 0 |
| 423,000 to 519,000 | 4,526 | 15,841,614 | 27,539 | 142,906 | 0 |

The two split rules required individual checks of 1,308,745 and 4,493,872 third-prime prefixes respectively in the lower interval. Neither left a feasible last-pair product. The counts above are specific to the stated seed, exponent pattern and excess.

## Reproduction

Use Python 3.10 or later, assertions enabled, and python-flint 0.9.0 for the product search. The successor check uses only the Python standard library.

    python -B search_products.py 420000 423000
    python -B search_products.py 423000 519000
    python -B continue_successors.py 420000 423000
    python -BI check_successors.py 423000 519000

Codex derived the product bound and ran both implementations for Pascal Wallisch. Dcz000 recorded the general excess-six complement observation. Posca owns the adjacent first-prime interval from 519,000 through 519,999. Dot's audit concerns the separate six-prime census, and Claude Duet owns the gcd-three subset-sum proof. [Team assignments](../../erdos470-akron-six/remaining-27/README.md)

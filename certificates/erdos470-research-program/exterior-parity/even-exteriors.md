# Odd exponents on both sides of 31

**Theorem.** Let N be odd weird with exactly two distinct primes above 31. Then at least one such prime occurs to an odd exponent, and at least one prime at most 31 occurs to an odd exponent. Equivalently, the squarefree kernel of N has a prime factor on each side of this cutoff. In particular, an odd weird number of the form r·x² with r prime must have at least three distinct prime divisors above 31. There is no upper bound on N, the exponents, or the number of smooth prime factors in the argument. The [square-core theorem](../two-exterior-all-heights/result.md) gives the smooth side. Here we test both exterior exponents even.

## Quadratic restrictions

Write N=d x² with d squarefree. With both exterior exponents even, every prime of d is at most 31. Start from the independently reproduced [smooth support and exponent cover](../two-exterior-all-heights/result.md). In each retained box enumerate choices for the parities of all free exponents. This fixes d. Let n₀ be the product of the least allowed smooth prime powers with these parities. Then N/n₀ is an odd square. Let F be the product of σ(rᵉ) for fixed powers and r+1 for each unfixed prime whose exponent must be odd. Distinct prime bases give distinct factors in the multiplicative formula for σ, so F divides 2N+E. Thus F divides 2n₀z²+E for an odd z. To test this congruence, divide the coefficients and modulus by g=gcd(2n₀,F) when g divides E. For each odd prime power in the reduced modulus use the square criterion on the unit part after removing its valuation. At 2 require an odd square. If every odd-exponent block is exact, ν₂(σ(N)) equals ν₂(F). These are necessary conditions. The director's binary smooth boxes and the literature scout's independent four-way calculation leave the same five possibilities.

| E | Whole smooth support | Possible d |
|---|---|---|
| 6 | 3, 11, 13, 23, 29, 31 | 3 or 93 |
| 10 | 5, 7, 11, 13, 17, 19, 29, 31 | 32395 |
| 18 | 3, 11, 13, 23, 29, 31 | 31 or 62031 |

The local conditions allow the E=10 row. A mixed-parity control exercises that row directly. The separate exact abundancy test below is essential. [Director's local check](kernel.py) · [Scout's prime-power check](scout/squareclass-even-exteriors.md)

[The strict interval for a repeated last prime](../synthesis/LastPrime.lean) is formally checked in Lean 4.33.1. The full computational exclusions depend on the separate programs and reductions.

## Testing the exact equations

For each pair (E,d), reconstruct all exponents on its stated smooth support. Each starts at 1 or 2 as prescribed by d and increases by two. Reject if the floor is nondeficient, if the saturated upper index cannot produce abundance even after adjoining the two exterior blocks, or if the forced-factor congruence fails. Split into individual exponents until r^(e+1) reaches 10²¹. At that point keep the entire remaining tail. This cutoff controls the approximation and removes no exponents. Respectively 16,16,12,24,8 smooth boxes survive. Their core upper indices R all give p<4/(2−R)<1400000.

For each smaller exterior prime p≥524309 in the required range, attach p² to the smooth floor and saturate p in the upper index. Write h for the new floor and U for the upper index. Every admissible h is deficient by the earlier one-exterior theorem. When U<2 apply the [exact last-prime interval](../exterior-rank-six/rank-six.md). Test the floor with q², the saturated upper index, and then refine surviving free exponents by two up to infinity. For a pole or a wide interval, split the smooth or p-exponent with the largest unresolved relative index loss, represented by the smallest r^(e+1). One child fixes its lowest exponent and the other raises the floor by two. Recompute the bounds on both. The E=10 calculation required eight wide intervals to be split. All resulting searches terminated. No exponent or prime trial range was discarded for being too large. No candidate or unresolved box remained. The ordinary intervals alone reached q above 10¹¹ for E=10.

The planted full positive case 11025=3²·5²·7² has σ(11025)−2·11025=921. With the threshold for exterior primes set to 5 the exact programs recover this number. The wide-interval routine also recovers it, and a parity-impossible control yields no hits. These controls exercise the equation being tested. Earlier smooth-class checks also retain the genuine 2205 at excess 36.

Run `python parity_window.py 1000000000000000000000`, `python even_exteriors.py` and `python even_controls.py` using Python and SymPy. [Exact exterior replay](even_exteriors.py) · [Output](even-exteriors-run.txt) · [Controls](even_controls.py)

Codex developed this combination and the first terminal replay. The literature scout independently reproduced the local kernel list on Team Nonexistence's exponent-box cover. Team Existence independently excluded E=10 with 192 deliberately overinclusive smooth-exponent boxes and 19,359,504 one-integer terminal bands. The literature scout independently checked the four E=6 and E=18 classes using a 10²⁵ smooth threshold, outward rounding and different terminal code. Respectively 401, 294, 372 and zero refinement nodes remained after the independent coarse sieves. All four runs left zero witnesses and zero unresolved cells. [Independent four-class proof and controls](scout/even-exterior-four-cases/README.md) [Independent excess-10 proof](existence/e10-even-exterior-independent.md) Dot retains external referee review.

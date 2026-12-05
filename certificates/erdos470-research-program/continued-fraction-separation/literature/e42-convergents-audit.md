# Audit of the rank-202 continued-fraction reduction

The mathematical reduction in [convergents.py](../ninetysecond/convergents.py) is sound under the previously established rank-202 hypotheses: the first 147 eligible primes through 1949 divide h, the 201 bases below the last are ≤4701, and the final prime z>10²²⁷. Running the director's source independently gives 119 visited nodes, 57 convergent exclusions, 3 abundant exclusions and no unresolved frontier. That is a same-source replay, not an independent implementation of the partition; Team Existence is conducting the latter.

## Exact approximation and the rational-target issue

At a node let W be the product of bases already fixed and S=σ(W²); let y be the product of the still-to-be-chosen predecessor bases. Then h=Wyz. Set

    α=7W²/(4S),  b=σ(y²)/y².

The exact equation gives

    α−b = [α(z+1) − 21/(4Sy²)]/(z²+z+1).

The numerator is positive for z>10²²⁷ (indeed for z≥3), while z(z+1)<z²+z+1. Consequently

    0 < α−b < α/z.

All prime factors of y are 2 modulo 3. Every prime factor of every Φ₃(q) for such q is 1 modulo 3, because 3∤Φ₃(q). Hence gcd(σ(y²),y)=1, and **b is already reduced with denominator exactly y²**. This is essential for the program's perfect-square denominator test; it would generally be false without the 3-free condition.

The routine uses Legendre's strict criterion: if |α−p/q|<1/(2q²) for reduced p/q, then p/q is a continued-fraction convergent. It first requires

    zfloor·(4S) > 2·(7W²)·ymax⁴,

which is exactly α/zfloor<1/(2ymax⁴). For any candidate q=y²≤ymax² this implies the strict Legendre bound. If the guard fails, the routine retains the node, as it should. Its other tests only retain convergents strictly below α whose denominator is a square between ymin² and ymax². Their numerator need not equal σ(y²), so this is a relaxation: a negative result is rigorous, a positive result is not a candidate.

Although α is rational, the standard criterion still applies. Write α=a/b₀ in lowest terms. Since p/q≠α, |α−p/q|≥1/(b₀q); the strict Legendre inequality forces q<b₀/2. Therefore the candidate convergent occurs before the terminal rational convergent in the canonical finite expansion. The routine's Euclidean algorithm correctly generates those convergents; denominators are nondecreasing, so breaking after ymax² is safe. [Legendre, *Essai sur la théorie des nombres* (1798), § I](https://www.cambridge.org/core/books/abs/essai-sur-la-theorie-des-nombres/des-fractions-continues/22A29CC14DFA442B96BF01E5F8613D54) · [Modern theorem including rational targets, Theorem 3.6](https://nitaj.users.lmno.cnrs.fr/RSAnitaj1.pdf#page=15)

## Interval and branching checks

The eligible primes are increasing. Among l remaining choices, the product of the first l is the minimum possible y and the product of the last l is its maximum, while the index factors Φ₃(q)/q² decrease with q. Therefore `best_num/best_den` really is the maximum possible predecessor index and `worst_num/worst_den` the minimum. Actual deficiency follows from the exact equation at z>42, and the approximation above gives J=b/α>1−1/z≥1−1/Z. Thus pruning a node whose best index is ≤1−1/Z, or whose worst index is ≥1, is valid, including equality endpoints.

The single-deletion test compares the maximum index after omitting one of the first l candidates with the necessary strict lower bound 1−1/Z. Replacing that candidate by the next candidate yields the maximum after omission; the predicate is monotone across those first l primes, so the binary search identifies a compulsory initial block. Remaining branching includes both possibilities for the next prime. Each recursive call either selects or discards an eligible prime, and the l count is updated accordingly. Insufficient remaining candidates are correctly discarded.

For the extra height bound, M=S/gcd(S,7) divides (Wyz)²+3. The same mod-3 separation makes W invertible modulo M. If R is the least residue of −3/W², then (yz)²≥R, even if R=0; thus z≥ceil(sqrt(R)/ymax). The program takes the maximum of that lower bound and Z. The final exact-terminal quadratic uses D=2d−σ(d) and discriminant σ(d)²+4D(σ(d)−42), correct for a final square z²; here σ(d)>42. The terminal path is not needed in the observed 119-node output.

## Earlier literature lane and its limitation

The classical rational-integrality bound alone is too weak for a 10⁻²²⁷ gap. For a deficient 7d² put δ=7d²−4σ(d²)>0. The compulsory 11 supplies 7|σ(d²), while odd d gives δ≡3 mod 8; hence δ≥35 and relative deficiency ≥5/d². The maximum d formed from the 147 forced bases plus the 54 largest remaining eligible primes through 4701 has 609 digits. [Pool replay](e42-near-product-gap.py) This does not rule out the required gap. General explicit linear-forms bounds, such as [Matveev's theorem](https://doi.org/10.1070/im2000v064n06ABEH000314), do not provide an immediately useful 227-digit bound for this many rational factors. No stronger directly applicable published sigma-gap theorem was located. The continued-fraction reduction avoids this limitation by exploiting the terminal height and small denominator at each node.

## Independent bilateral uniform replay

The director subsequently extended the argument from an empty prefix and used a two-sided interval. The independent [e42-uniform-cf-audit.py](e42-uniform-cf-audit.py) uses its own prime sieve, an explicit stack, separate numerator and denominator products, and single compulsory selections rather than the director's binary-search batch. It reproduces 1307 visited nodes, 594 convergent leaves, 60 abundant leaves, and no remaining branches. It also checks the palette bounds separately using exact integers.

For a hypothetical J=σ(7d²)/(14d²) with |J−1|<1/Z, one has |α−b|<α/Z. Therefore the same Legendre test is valid without a sign restriction and includes J=1. A branch is discarded when its maximal index is ≤1−1/Z or its minimal index is ≥1+1/Z; equality cannot occur in the open target interval. The required-prime deletion remains valid because every possible point of that interval is above 1−1/Z. The same proof of square reduced denominators applies.

The replay covers exactly 201 bases in the 317-prime palette 11≤q≤4701, q≡2 mod 3, q∉{23,41}. It also verifies that the optimum with at most 200 bases, and the optimum with 201 bases and largest q≥4702, both lie below 1−1/Z. In the alternative weirdness branch, the optimum with 11 omitted and at most 201 bases lies below that threshold, even allowing 23. Consequently the bilateral gap holds for every relevant squarefree d of at most 201 bases, irrespective of how large the bases are; all sets with fewer than 201 are in the strictly deficient part.

Finally, for any such deficient seed with J≤1−1/Z and a fresh prime z≥Z at an arbitrary positive exponent e,

    σ(z^e)/z^e < z/(z−1) ≤ Z/(Z−1),
    J·σ(z^e)/z^e < 1.

Thus the appended integer is still deficient. This transfer does not assume excess 42 or a fixed terminal exponent. It does assume the indicated prime-palette and weirdness exclusions and does not address 202 or more bases in d.

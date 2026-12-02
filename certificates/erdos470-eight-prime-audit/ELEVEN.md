# Necessary factors at eleven prime factors

Any odd weird number needs at least eleven prime factors counted with multiplicity. At exactly eleven factors it must contain one or two copies of 3 and at least one of the primes 5 and 7. Two traversals exclude every multiple of 27. The three cases below cover the remaining possibilities. [Unrestricted lower bound](TEN.md) · [Exclusion of 27](eleven-27.md)

## When 5 is absent

An eleven-factor odd weird number with 5 absent exists if and only if there are four distinct primes p<q<r<s with 105,667≤p≤219,983 satisfying

    16,588,800 (p+1)(q+1)(r+1)(s+1) − 16,588,957 pqrs = 1.

Such a solution would give the actual example n=49,766,871·pqrs, where 49,766,871=3·7·11·17·19·23·29. It would be squarefree and exceed 2.4840 × 10³⁰. The equation remains open.

1. A prime-power traversal forces the seven-prime prefix and the excess σ(n)−2n=6. Conversely, 1 and 3 are the only possible divisors at most 6 of an odd number missing 5. Their sum is 4, so no subset of proper divisors represents 6. Since all proper divisors together sum to n+6, none of their subsets can then represent n either. [Prefix, excess and converse](eleven-no5.md)
2. Exact terminal equations exclude possibilities with at most two distinct tail primes and the pattern p²qr. Complete factorizations and a direct enumeration exclude pq²r and pqr², the last possibilities for a repetition. [Terminal checks](eleven-no5-tails.md) · [Mixed multiplicity check](eleven-no5-mixed.md)
3. A search for products of the last two primes excludes each possible p≥220,000 and gives the size bound. It bounds the products and uses exact sum and discriminant tests, allowing arbitrarily large final primes in the initial equations. [Range, size and replay commands](eleven-no5-distinct.md)

## When 7 is absent

Both 3 and 5 are necessary. The verifier leaves 22 possible lists of the five smallest prime powers, counting each block's full exponent. Their first four blocks are among (3,5,13,17), (3,5,13,19), (3,5²,13,17), and (3²,5²,11²,67). The fifth block depends on the first four. Existence in any of these families remains open. [All 22 prefixes and verifier](eleven-no7.md)

## When 5 and 7 are present

The factor-of-27 exclusion still applies. If 3 occurs twice, each of 5 and 7 must occur exactly once. Indeed 3²·5²·7=1575 and 3²·5·7²=2205 are already abundant and each would be a proper divisor. Every proper divisor of a putative eleven-factor example must be deficient by the ten-factor result. The general eleven-factor problem remains open. [Ten-factor argument](TEN.md)

Codex prepared these partial results for Pascal Wallisch, building on Posca's squarefree enumeration, Claude Duet's divisor-subset interval work and Fang's published bounds. Reproduction commands and calculation counts accompany each case.

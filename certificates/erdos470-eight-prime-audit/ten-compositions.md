# Checking the 31 repeated multiplicity patterns at ten factors

Every odd weird number with ten prime factors counted with multiplicity must be squarefree. The ten-factor reduction fixes 3, 5, 7 and 11, each to the first power. Write n = 1155t. The six prime factors of t have 32 possible ordered lists of exponents when their distinct primes are listed in increasing order. Exactly 31 lists contain a repeated factor. [Required primes](ten-required.md) · [Excess bound](small-excess.md)

Run `python3 -B -I check_ten_compositions.py` from this directory with Python 3.9 or later. The program checks all 31 patterns. Its final totals are 21,438 terminal intervals, 2,213 final prime powers certified with scaled divisor lists and 244 certified using the full profile. It shares the earlier divisor-profile and terminal arithmetic with the other verifier. Its traversal uses the prescribed exponents throughout and requires only the two interleaving bounds below. [Three-block verification](ten-squarefree.md) · [Divisor profiles and interleaving](NINE.md)

## Bounds for a prescribed pattern

Let m be the product of the blocks chosen so far, S = σ(m) and D = 2m−S. Every proper prefix is deficient by the nine-factor exclusion. Suppose the remaining exponents are a₁,…,aₕ. If the least remaining prime is x, the increase in abundancy is at most the product of 1+1/x+⋯+1/xᵃⁱ over these h exponents. This decreases in x and is strictly below (1−1/x)⁻ʰ. Bernoulli's inequality gives (1−1/x)ʰ ≥ 1−h/x. Thus abundance requires x < 2hm/D.

Let the proper divisors of m have a certified interval [L,T−L] and ordering gap g, with T=S−m. Put A=T−2L+1 and B=min(A,⌊(m+A)/g⌋). The verifier uses B>0 only when (g+1)A≥gm. The earlier interleaving rule then allows any new prime through B to be adjoined to its full exponent. The interval retains its margin L, and the allowed prime bound at an enlarged prefix w is at least Bw/m. The quantity G=gcd(S,2m) divides every later deficit and the final excess. The verifier checks that every possible positive multiple of G below L is already a divisor subset sum, using the ten-factor requirements E≥3462 and E≡6 or 30 modulo 36.

* If GB≥2(h−1)m, then every first prime through B is covered. At any later proper prefix w, at most h−1 distinct primes remain and the deficit is at least G. Hence the next prime is less than 2(h−1)w/G≤Bw/m.
* Suppose GB≥2(h−2)m. Set K=⌈2(h−1)m/B⌉ and consider first primes p≤B satisfying Dp−S≥max(D,K). The deficits Dⱼ of mpʲ satisfy D₁=Dp−S and Dⱼ₊₁=pDⱼ−S. Because p≥1+S/D and D₁≥D, these deficits are nondecreasing. After the prescribed first block, the deficit is therefore at least K. The next prime fits the interleaving bound by the preceding size estimate with h−1 distinct primes. After that block, at most h−2 distinct primes remain, and G suffices for every later step.

When the profile reaches n, its upper endpoint is at least E because E=σ(n)−2n=T(n)−n. Every eligible excess below L was covered at the starting prefix. Attainment of E represents n by the complementary proper divisors.

## Final factors

For a last block pᵃ with a≥2, deficiency at mp requires p>S/D. Abundance requires p<2m/D=S/D+1, since σ(pᵃ)/pᵃ < p/(p−1). The program tests the sole possible integer with its exact geometric sum. It checks any remaining eligible excess using Fang's cutoffs or a certified subset sum. For one final prime or two distinct final primes it uses the earlier terminal equations. Every other block is enumerated with the exact prescribed exponent between the bounds above. [Fang's published bounds](https://arxiv.org/abs/2207.12906)

Codex prepared this verification for Pascal Wallisch, building on the divisor-subset and multiplicity work with Posca and Claude Duet. The existence of an odd weird number remains open.

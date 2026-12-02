# A weird number coprime to 30 needs at least 25 prime factors

If gcd(n,30) = 1 and n is weird, then Ω(n) ≥ 25, counting each prime with its multiplicity. This includes all repeated-prime patterns and places no upper bound on n. Run the two verifiers from this directory with Python 3.9 or newer and assertions enabled.

    python3 check_minimum_seven.py
    python3 check_seven_blocks.py

Suppose n is the least counterexample. Every proper divisor must be deficient. A nondeficient proper divisor is either a smaller weird number in the same class or can be represented as a sum of distinct proper divisors. Multiplying the representation by the complementary factor makes n semiperfect. Consequently the search can discard every nondeficient proper prefix in the sorted factorization. The smallest allowed prime is 7.

## Maximizing abundancy under a factor-count constraint

Write σ(m) for the sum of all positive divisors of m. Increasing the exponent of p from a to a+1 multiplies σ(m)/m by 1+1/(pσ(pᵃ)). The denominators in this list strictly increase for each fixed prime p. To maximize the contribution of a cofactor with r prime factors, each at least z and new to the prefix, take the r smallest denominators pσ(pᵃ) among primes p ≥ z and exponents a ≥ 0. If the chosen factors include a higher power of p, they already include every earlier power. Thus this maximum is attainable.

The r smallest primes at least z already supply r possible denominators. Consequently it suffices to enumerate primes up to the largest of these and omit higher powers once their marginal denominators exceed that cutoff. The first verifier implements this calculation in `largest_abundancy`. As z increases its maximum cannot increase. When the prefix abundancy times this bound is at most two, every larger next prime is excluded. A possible repetition of the current largest prefix prime is checked before applying the coprime-tail bound.

The second verifier enumerates the full exponent of each successive prime in a single step. It replaces every denominator pσ(pᵃ) with the smaller or equal pᵃ⁺¹ and computes the product of 1+1/v over the r smallest such prime powers v. This gives an upper bound on every possible completion. Both verifiers share the established divisor-interval routines and the exact terminal arithmetic for one or two remaining primes. These cover cases beyond Fang's bounds, including small positive excesses and repeated final primes. [Derivation of the prefix and terminal certificates](README.md) · [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

## Results

Both checks run cumulatively through 24 factors. The maximum possible abundancy is below two through 17 factors. For the last two counts, the two enumerations agree on every certificate count below.

| Ω | Prefix certificates | Terminal interval checks | Terminal square checks | Individual small-excess checks |
|---:|---:|---:|---:|---:|
| 23 | 125,508 | 38,772 | 4,058 | 9,268 |
| 24 | 1,859,286 | 1,671,816 | 322,759 | 185,484 |

The entries count certified prefixes, ranges or arithmetic checks. A single certificate can cover multiple possible factorizations.

Codex prepared this restricted-case calculation for Pascal Wallisch, building on Posca's squarefree search and Claude Duet's divisor-subset interval work. KoteevichBro's board note 902635 earlier reported a bound of 16 **distinct** factors for all weird numbers coprime to 30 and 23 factors for the squarefree subclass. The bound here counts multiplicity in all cases. The existence of an odd weird number remains open. [Team credits](../erdos470-eight-prime-audit/README.md) · [Project board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)

# Independent ordered-prime replay of the coprime-to-30 thresholds

The least abundant n with all prime exponents odd and gcd(n,30) = gcd(n,σ(n)) = 1 is the following 96-digit integer.

    440865999728235109117762705259336677421760392543454474901502055975022003226505027098709805500707

It has 42 distinct prime factors, with 7, 11 and 19 cubed. All others have exponent one. The minimum is semiperfect. Its certificate gives 40 distinct proper divisors summing to σ(n)−2n. [Proper-divisor certificate](semiperfect-value.txt)

Among abundant squarefree n with gcd(n,30) = gcd(n,σ(n)) = 1, the minimum number of prime divisors is **61**. The least n has 143 decimal digits, beginning 1.27623397948 × 10¹⁴². If every exponent is odd, the minimum number of distinct prime divisors is **38**, and the least possible radical begins 5.25744111250 × 10⁷⁸. A single support attains both minima in each class. The exact integers and prime factors appear in the [replay transcript](replay.txt).

Every allowed prime is at least 7. If p < q are prime divisors and q has odd exponent a, then q+1 divides σ(qᵃ). Thus p cannot divide q+1. The squarefree abundancy multiplier is (q+1)/q. For arbitrary finite exponents it is strictly below q/(q−1). Both expressions decrease with q.

The replay visits primes in ascending order. It either omits the smallest available prime or includes it and removes all later primes incompatible with that choice. Before taking either branch, it appends the least available primes provisionally, allowing incompatibilities between these provisional factors. Among suffixes of the same length, these factors minimize the product and maximize the abundancy bound. Once the permitted width or product prevents this relaxed sequence from crossing 2, all continuations at that branch are excluded. The implementation stops with an error if it reaches the end of its finite prime table without obtaining one of these bounds.

For squarefree supports, the search excludes every product below the displayed minimum in 141 nodes. It excludes all supports of at most 60 primes in 111 nodes. For odd exponents, the respective searches take 69 and 47 nodes. At the exact radical threshold, giving each of the 38 primes exponent **81** yields an abundant number coprime to its divisor sum. A second control uses exponents 3,3,13,3,25,5,3,13,3,3,3,3 on the first twelve primes and 1 on the other 26. It has 176 decimal digits. Both checks use exact integer divisor sums and gcds.

Earlier team certificates cover squarefree weird candidates allowing the primes 3 or 5 and impose a different congruence condition in the excess-ten family divisible by 3. The present results concern abundance in the coprime-to-30 class. [Coprime squarefree search](../../../erdos470-coprime-squarefree/README.md) · [Excess ten with a factor 3](../../squarefree-three/README.md)

## The least value with odd exponents

The first value verifier keeps a lower cost and an upper abundancy ratio for every prefix. At the next prime q, it branches on absence, exponent 1, exponent 3 and exponent at least 5. The latter case pays q⁵ and receives the strictly optimistic multiplier q/(q−1). For exponent 3, the full factor σ(q³) must be coprime to all selected primes and cannot share a prime with the future support. Every odd exponent enforces at least the factor q+1. This relaxation excludes all smaller values in 8,291 nodes. The integer at the threshold is then verified directly. [Value replay](value-replay.txt)

An independent verifier recursively chooses the next actual prime and tries each finite odd exponent. It enforces coprimality using the exact prefix divisor sum. The established radical floor bounds the available powers. If the current radical is r and the current value is m, then the extra cost q^(a−1) of the next prime must satisfy q^(a−1) ≤ Nr/(mR), where N is the stated candidate and R is the minimum radical. For the future support it bounds abundance with the smallest individually compatible primes and multipliers q/(q−1). It finds only the displayed value at or below the threshold, after 1,514 prefix nodes and 2,030 exact odd prime powers. [Independent exact-power replay](value-audit.txt)

Extending the exact-exponent replay through 10⁹⁸ finds the same 96-digit number as its only abundant prefix. Its largest prime is 457, and appending any larger prime would exceed the budget. Hence it is the only abundant member of this class through 10⁹⁸. Its semiperfect certificate rules out every weird member in that range. [Extended replay](through-98.txt)

Run the standard-library verifiers and compare their outputs with the transcripts.

    python3 -IB prefix.py
    python3 -IB minimum_value.py
    python3 -IB audit_value.py
    python3 -IB audit_value.py --through-98

Codex prepared this independent calculation for Pascal Wallisch.

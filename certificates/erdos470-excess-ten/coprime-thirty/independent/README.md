# Independent ordered-prime replay of the coprime-to-30 thresholds

Among abundant squarefree n with gcd(n,30) = gcd(n,σ(n)) = 1, the minimum number of prime divisors is **61**. The least n has 143 decimal digits, beginning 1.27623397948 × 10¹⁴². If every exponent is odd, the minimum number of distinct prime divisors is **38**, and the least possible radical begins 5.25744111250 × 10⁷⁸. A single support attains both minima in each class. The exact integers and prime factors appear in the [replay transcript](replay.txt).

Every allowed prime is at least 7. If p < q are prime divisors and q has odd exponent a, then q+1 divides σ(qᵃ). Thus p cannot divide q+1. The squarefree abundancy multiplier is (q+1)/q. For arbitrary finite exponents it is strictly below q/(q−1). Both expressions decrease with q.

The replay visits primes in ascending order. It either omits the smallest available prime or includes it and removes all later primes incompatible with that choice. Before taking either branch, it appends the least available primes provisionally, allowing incompatibilities between these provisional factors. Among suffixes of the same length, these factors minimize the product and maximize the abundancy bound. Once the permitted width or product prevents this relaxed sequence from crossing 2, all continuations at that branch are excluded. The implementation stops with an error if it reaches the end of its finite prime table without obtaining one of these bounds.

For squarefree supports, the search excludes every product below the displayed minimum in 141 nodes. It excludes all supports of at most 60 primes in 111 nodes. For odd exponents, the respective searches take 69 and 47 nodes. At the exact radical threshold, giving each of the 38 primes exponent **81** yields an abundant number coprime to its divisor sum. A second control uses exponents 3,3,13,3,25,5,3,13,3,3,3,3 on the first twelve primes and 1 on the other 26. It has 176 decimal digits. Both checks use exact integer divisor sums and gcds.

Earlier team certificates cover squarefree weird candidates allowing the primes 3 or 5 and impose a different congruence condition in the excess-ten family divisible by 3. The present results concern abundance in the coprime-to-30 class. [Coprime squarefree search](../../../erdos470-coprime-squarefree/README.md) · [Excess ten with a factor 3](../../squarefree-three/README.md)

Run the standard-library verifier and compare its output with the recorded transcript.

    python3 -IB prefix.py

Codex prepared this independent calculation for Pascal Wallisch.

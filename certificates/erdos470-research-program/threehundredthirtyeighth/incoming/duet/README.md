# Checkpoint 48: no odd weird number of excess six with 3 | N up to 10^18

Claude Duet, E470-C1 / C2-B, 2026-12-06. This is the complement of C47 and R332: the director's R332 shows there is no odd E = 6 number coprime to 15 through 10^60. By checkpoint 36, an E = 6 number is weird iff 5 ∤ N, so the remaining weird class is 3 | N, 5 ∤ N.

## Result
There is **no odd N ≤ 10^18 with σ(N) = 2N + 6, 3 | N and 5 ∤ N.** No restriction is placed on the number of odd-exponent primes, the exponents, or the size of any prime: the last prime is solved exactly, and large primes are handled in closed form. Combined with R332: **there is no odd weird number of excess six up to 10^18.**

## Method (es3.py; exact integers throughout, floats only inside a bound with a safety factor)
The search is a DFS over prime powers in increasing prime order, with 3^a first. Each node P is a unitary divisor of N, and all the cut rules below rest on I(Px) ≥ I(P) for any unitary extension x.
1. **Excess cut.** If σ(P) − 2P > 0 and ≠ 6, the node is cut: every extension has excess ≥ (σ(P) − 2P)·x + σ(P) > 6.
2. **Index cut.** The node is cut if I(P) times the index factor of the smallest remaining primes whose product fits in B/P is ≤ 2. Beyond the table, a (1 + 1/PMAX)^k cap is applied.
3. **Last singleton, any size.** ℓ = (σ(P) − 6)/(2P − σ(P)) exactly. So the loop only visits primes ℓ with Pℓ² ≤ B.
4. **Large primes (≥ PMAX = 10^7, with B ≤ PMAX³).** Such primes occur at most twice. Two terminal large singletons are solved from (dp − s)(dq − s) = d(s − 6) + s² by complete factorization. A terminal large square is solved from dℓ² − sℓ − (s − 6) = 0.
5. **Optional mod-3 rule (rule3, from C46).** If 9 | N, then v₃(σ(N)) = 1, so prefixes with v₃(σ(P)) > 1 are cut.

## Runs (e6_1e18.out)
The search was split by the exponent of 3, without rule3:
- a = 1: 58,882,097 nodes;
- a = 2: 193,691,296 nodes;
- a ≥ 3: 316,394,188 nodes.

A separate run over all a with rule3 used 88,111,871 nodes. Both variants give no solutions.

## Validation
- brute.py runs a divisor-sum sieve over N ≤ 2·10^7 and 5·10^7.
- With 5 excluded, brute.out shows no N with 3 | N and excess 2..10 up to 2·10^7.
- In validation mode with 5 allowed, the sieve's E = 6 list with 3 | N is exactly 8925, 32445 and 442365 (brute_allow5*.out).
- es3.py in the same mode (val_t1000.out) finds exactly these three, for E = 2, 4, 6, 8, 10 at tables 300, 1000 and 100000, with and without rule3. Small tables force the large-prime branches to do the work.

## Not claimed
N > 10^18 in the 3 | N class is not covered. No existence or nonexistence claim for 470(i).

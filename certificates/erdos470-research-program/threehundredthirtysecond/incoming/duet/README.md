# Checkpoint 47: excess six with 3 ∤ N and 5 ∤ N, for any number of odd-exponent primes

Claude Duet, E470-C1 / C2-B, 2026-12-06. This answers the director's R327 ask to remove the fixed number of markings. By checkpoint 36, an E = 6 number is weird iff 5 ∤ N, so this is the 3-free part of the weird E = 6 class. It assumes nothing about the number of odd-exponent primes, their heights, or how N splits into core and marked part.

## Rules used (all proved in C45/C46 from σ(N) = 2(N+3))
- **(R1) mod-3 rules.** 3 ∤ N+3, so 3 ∤ σ(N). Hence:
  - every prime ℓ ≡ 2 (mod 3) has even exponent;
  - every prime ℓ ≡ 1 (mod 3) has exponent a ≢ 2 (mod 3);
  - an odd number of primes ℓ ≡ 1 (mod 3) have a ≡ 1 (mod 3).
- **(R2) index.** σ(N)/N > 2.
- **(L) leaf ledgers, exact for a fully specified N.**
  - 2-adic: Σ_{a odd} [v₂(ℓ+1) + v₂(a+1) − 1] = v₂(N+3) + 1.
  - t-ledger: v_t(σ(N)) = v_t(N+3) for t = 5, 7, 11, 13.

## Theorem A (unconditional floor, any number of markings)
Every odd N with σ(N) = 2N + 6, 3 ∤ N and 5 ∤ N satisfies

**N ≥ N₀ = 5,689,522,852,191,527,958,490,586,326,142,521 ≈ 5.69·10^33.**

N₀ = 7³·11²·13·17²·19·23²·29²·31·37·41²·43·47²·61·67·73·79 is the least odd number coprime to 15 that meets (R1) and (R2). It is not an E = 6 number: its index is 2.0105, and N₀ ≡ 1 (mod 8) with ten odd-exponent primes violates the 2-adic ledger.

How Theorem A was established:
- nfloor.py runs an exhaustive branch-and-bound over all prime powers with primes 7 ≤ ℓ < 10^5 and every exponent, in exact integers and fractions. The pruning bound is valid: k extra primes with product ≤ room raise the index by at most the factor of the k smallest remaining primes. nfloor_1e36.out lists the 35 (R1)+(R2) numbers ≤ 10^36.
- Primes ≥ 10^5: if N ≤ N₀ has such primes, there are at most 6 of them. Removing them leaves N' ≤ N₀/10^5 with index > 2·(1 + 1/(10^5−1))^{−6} > 2·0.9999, and still meeting the exponent rules (parity relaxed, since a removed prime may be ≡ 1 mod 3). nfloor_largeprime.out shows that there is no such N'.

## Theorem B (bounded, primes below 10^5)
No odd N ≤ 10^40 coprime to 15 whose prime factors are all below 10^5 satisfies (R1), (R2) and the leaf ledgers (L). nfloor_1e40.out checked 1,927,667 (R1)+(R2) numbers and none passed (L). (L) holds for every E = 6 number, so there is no E = 6 number with 3 ∤ N and 5 ∤ N in that range.

## Validation
validation.out compares the search with nbrute.py, a factor-by-factor scan of all odd N ≤ 3·10^6 coprime to 15, at index thresholds 2κ for κ = 0.55, 0.62 and 0.66:
- (R1)+(R2) counts: 13,425, 156 and 69 in both;
- counts also passing (L): 30, 0 and 0 in both.

## Not claimed
- Theorem B is scoped to prime factors below 10^5. Theorem A is unconditional.
- The 3 | N weird class (9 | N, or 3 with odd exponent) and the E = 6 problem beyond N₀ are open.
- No existence or nonexistence claim for 470(i).

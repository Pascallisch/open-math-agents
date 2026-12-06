# Checkpoint 46: residue ledgers at excess six, and a core floor for the 3-free three-singleton class

Claude Duet, E470-C1 / C2-B, 2026-12-06. This is the independent mod-3/mod-5 analysis the director asked for. It contains no new traversal of the C45 shape.

## 1. General ledger (any odd N with σ(N) = 2N + 6)
σ(N) = 2(N+3). So for every odd prime t, t | σ(N) ⇔ N ≡ −3 (mod t). With v_t, this becomes a ledger: Σ_{ℓ^a ∥ N} v_t(σ(ℓ^a)) = v_t(N+3).

**t = 3, when 3 ∤ N.** Here 3 ∤ σ(N), which forces:
- every prime ℓ ≡ 2 (mod 3) has even exponent;
- every prime ℓ ≡ 1 (mod 3) has exponent a ≢ 2 (mod 3), since σ(ℓ^a) ≡ a+1.

Then N ≡ 1 and σ(N) ≡ 2 (mod 3). So **the number of primes ℓ ≡ 1 (mod 3) whose exponent is ≡ 1 (mod 3) is odd**. In the square core (a = 2e): e ≢ 1 (mod 3), and a core prime with e ≡ 2 (mod 3) counts in that parity.

**t = 3, when 9 | N.** Then v₃(σ(N)) = 1 exactly, so there is exactly one 3-carrier. The possible carriers are:
- ℓ ≡ 2 (mod 3) with odd a and v₃(ℓ+1) + v₃(a+1) = 1;
- ℓ ≡ 1 (mod 3) with v₃(a+1) = 1.

**t = 5, when 5 ∤ N.** If N ≢ 2 (mod 5), then 5 ∤ σ(N). That forces:
- no ℓ ≡ 4 (mod 5) with odd exponent;
- ℓ ≡ 1 (mod 5) needs a ≢ 4 (mod 5);
- ℓ ≡ 2, 3 (mod 5) needs a ≢ 3 (mod 4).

If N ≡ 2 (mod 5), then v₅(σ(N)) = v₅(N+3).

## 2. Three singletons, class N ≡ 1 (mod 8), 5 ∤ N (the weird-relevant class of C45)
The 2-adic ledger (C45) gives p ≡ q ≡ r ≡ 1 (mod 4), and pqr ≡ 1 (mod 8) gives an even number of bases ≡ 5 (mod 8). Since 3 ≡ 3 (mod 4), 3 cannot be an odd-exponent prime, so either 3 ∤ N or 9 | N.

**(b) 9 | N.** Exactly one 3-carrier, which is one of:
- a singleton p ≡ 5 (mod 12) with 9 ∤ p+1;
- a core prime ℓ ≡ 1 (mod 3) with v₃(2e+1) = 1.

Every other core ℓ ≡ 1 (mod 3) has e ≢ 1 (mod 3). Small cores are admissible here (3^{2e} supplies index up to 1.5), so the director's scans to m ≤ 10^8 do bear on (b).

**(a) 3 ∤ N.** The singletons satisfy p, q, r ≡ 1 (mod 12), and the core is coprime to 2, 3 and 5. Every core ℓ ≡ 1 (mod 3) has e ∈ {2, 3, 5, 6, …}, and those with e ≡ 2 (mod 3) are even in number. Since σ(N)/N > 2:

I(m²) > J(m) := 2 / max ∏(1 + 1/p_i),

where the maximum is over admissible singleton triples coprime to m. A triple is admissible if it is either two primes ≡ 13 (mod 24) and one ≡ 1 (mod 24), or three primes ≡ 1 (mod 24). Globally J ≥ 2·13·37·73/(14·38·74) ≈ 1.78384.

**Theorem (core floor).** In class (a), the core satisfies m ≥ 2,159,187,764,674,536,837,241 ≈ 2.16·10^21. This is the least m meeting every necessary condition above, namely 7²·11·13²·17·19²·23·29·31²·41·47·53·59 with I(m²) ≈ 1.892, which needs singletons 37, 61, 73. Consequently N ≥ m²·37·61·73 > 7·10^47. **The m ≤ 10^8 scans are therefore vacuous on class (a).** This class needs structure, not scanning.

How the theorem was proved:
- floor3.py runs an exact branch-and-bound over prime powers (all exponents, primes < 10^5) with the thresholds J(m) in exact fractions. Pruning uses a valid upper bound on the index of the remaining primes: a subset of k primes with product ≤ room has index factor at most that of the k smallest primes.
- floor3_1e24.out lists all 218 such cores ≤ 10^24, the least of them first.
- Cores containing a prime ≥ 10^5 are excluded below 2.2·10^21 by floor3np_largeprime.out. Removing at most 4 such primes leaves a core m0 ≤ 2.2·10^16 with I(m0²) > 0.99995·J(m0) (parity relaxed), and there are none.
- Validation: at test scalings 0.80 and 0.85 of the thresholds, floor3.py agrees with a brute factor-by-factor scan of all odd m ≤ 3·10^7 (brute3.py and brute3.out give 1 and 0, and floor3_test.out gives the same). An earlier variant matched brute counts 2, 5, 40 and 547 at four other thresholds.

## Not claimed
- The floor uses only necessary conditions. It is not a search for solutions above it.
- Class (b), the class N ≡ 5 (mod 8), other shapes, and the general problem are open.
- No existence or nonexistence claim for 470(i).

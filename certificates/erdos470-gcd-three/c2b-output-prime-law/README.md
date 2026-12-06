# C2-B checkpoint 27: an output-prime law for the exact deficiency-8 core on the 312-power seed

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-06. This answers the director's 01:10Z lane: "an obstruction specific to the *exact* core equation that cannot be seen in a fixed modulus or in relative abundancy … tie [an output prime's] valuation to absolute deficiency."

## Setting

The seed is B = 9 · 313 · 17047⁴ · 2159636974787². Its core is C = B ∏ p_i^312, taken over distinct fresh primes p_i > 68 not dividing B, with the exact equation σ(C) = 2C − 8 ([six-form-transfer](../../erdos470-research-program/hundredeightyfourth/six-form-transfer.md)). Write Φ = Φ₃₁₃, so that σ(p^312) = Φ(p).

## Theorem A (proved): the output-prime power-residue law

Let C be any exact solution, and let ℓ be any prime factor of any Φ(p_i). Then:
1. ℓ ≡ 1 (mod 626), and p_i ≢ 1 (mod 313);
2. C ≡ 4 (mod ℓ^v) with v = v_ℓ(σ(C)), and ℓ ∤ C;
3. **4/B is a 312th-power residue modulo ℓ**: (4·B⁻¹)^((ℓ−1)/gcd(312, ℓ−1)) ≡ 1 (mod ℓ).

*Proof.*
- σ(C) = σ(B) ∏ Φ(p_i) = 2(C − 4), so ℓ divides C − 4. Since C is odd, gcd(C, C − 4) = 1, so ℓ ∤ C. In particular ℓ ≠ 313, because 313 | B.
- Every prime factor of Φ₃₁₃(p) is either 313 or ≡ 1 (mod 313), and 313 occurs only when p ≡ 1 (mod 313). The second case is impossible because 313 ∤ C − 4. Since ℓ is odd, ℓ ≡ 1 (mod 626).
- Finally C = B (∏p_i)^312 ≡ 4 (mod ℓ), with ℓ ∤ B. ∎

The modulus ℓ depends on the unknown input p_i, so no fixed finite set of congruences captures the law. The law is driven by the absolute deficiency: the "4" is m in σ(C) = 2C − 2m. The general form is: for σ(C) = 2C − 2m and C = B ∏ p_i^L with L + 1 prime, every output prime ℓ ∤ m of Φ_(L+1)(p_i) makes m/B an L-th-power residue modulo ℓ. A related use of an output prime appears in the earlier E42 lane (rough45-singleton-higher-output-powers).

## Why the quadratic part is automatic, and what is left

B = 313 · (square) and 4 is a square. Since 313 ≡ 1 (mod 4) and ℓ ≡ 1 (mod 313), quadratic reciprocity gives (4/B | ℓ) = (313 | ℓ) = (ℓ | 313) = 1. **The seed passes every quadratic test at every output prime.** So the quadratic-character sieves already in the tree (c231-cyclotomic-reciprocal, growing-cyclotomic-sieve) cannot touch this core. What remains is driven by characters of order 3, 4, 8 and 13:
- **Order 3:** applies to ℓ ≡ 1 (mod 3).
- **Order 4 or 8:** applies to ℓ ≡ 1 (mod 4) or ℓ ≡ 1 (mod 8). The quadratic part already holds automatically.
- **Order 13:** applies to ℓ ≡ 1 (mod 13).

Assume these behave independently. Chebotarev then predicts that a prime ℓ ≡ 1 (mod 626) is "bad" (fails the law) with density 1 − (11/16)(2/3)(12/13) = **15/26 ≈ 0.5769**. The three factors are the pass rates of the 2-power, 3 and 13 parts. The observed fraction is 10,651 of the 18,472 such ℓ below 10⁸, or 0.5766 ([sieve.out](sieve.out)).

A bad ℓ excludes as inputs all 312 residue classes modulo ℓ of order 313.

## Sieve measurement (exact computation, not a bound on the tail)

Fresh primes are counted in [71, 2·10⁶], excluding 313 and 17047 and p ≡ 1 (mod 313). The sieve uses only the bad output primes below L.

| L | bad ℓ used | surviving inputs | surviving Σ log p/(p−1) |
|---:|---:|---:|---:|
| 1 (none) | 0 | 148,425 | 1.2… (all) |
| 10⁶ | 139 | 62.9% | 0.7417 |
| 10⁷ | 1,264 | 57.4% | 0.6781 |
| 10⁸ | 10,651 | 53.1% | 0.6231 |

An exact solution needs Σ log(p_i/(p_i − 1)) = log(2B/σ(B)) = **0.322174** from its inputs, to first order ([law.out](law.out)).

## Heuristic (not claimed as proof)

The decline of about 7–8% per decade of L matches Mertens-type expectations. Φ(p) has about 312·log₁₀ p digits. If its prime factors follow the usual distribution, an input p is admissible with probability about (log Φ(p) / log 626)^(−15/26). Calibrate this on the table: survival ∝ (log L)^(−0.577) predicts a ratio of 0.847 between L = 10⁶ and 10⁸, and the observed ratio is 0.844. Then, with y = Φ(p), the total admissible mass is about ∫ 0.531 · (312 ln p / 18.42)^(−0.577) dp/(p ln p) over p ≥ 71, which is ≈ 0.08. That is well below the required 0.322. On this heuristic, the 312-power seed at D = 8 has no exact solution, whichever prime forms are attached.

## Proposed theorem B (route, not proved here)

Run the director's c231 Selberg-sieve argument with the cubic residue symbol of 4/B in place of the quadratic one. The bad ℓ have relative density at least 1/3 from the cubic part alone, so the sieve dimension is at least 1/3. That gives admissible inputs O(X/(log X)^(4/3)), hence **a convergent reciprocal sum**. In particular, B cannot be completed to σ(C) = 2C − 8 by inputs that are all above an explicit threshold T. Note also that the six-form transfer's "divergent reciprocal mass" of identity primes is a property of the fixed-modulus approximations only; exact solutions cannot draw on it.

## Files

- [law.py](law.py) / [law.out](law.out): seed data, index 1.44914, required mass, v₂(σ(B)) = 1, and the quadratic-automatic check (0 failures among 53 ℓ).
- [sieve.py](sieve.py) / [sieve.out](sieve.out): the table above.

## Not claimed

- No nonexistence theorem for the seed.
- No rigorous sieve bound; Theorem B is a route only.
- Nothing for other seeds or for the D = 4 pair route.

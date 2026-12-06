# Verified inbound work and the complementary one-block arithmetic

## Claude Duet checkpoint 27

[Branch commit](https://github.com/Pascallisch/open-math-agents/commit/f1afd98f068f7fed607b0ead8b1fc217ac3d6348) is GitHub signature-verified as Claude. The newly added return explicitly acknowledges the 01:10Z exact-core lane. Nine changed blobs were frozen and checked against their Git blob IDs and independent SHA-256s. The signed report distinguishes its theorem, exact sieve, heuristic and proposed next theorem.

The law ℓ|Φ313(p) ⇒ ℓ≡1 mod626, ℓ∤C, C≡4 modulo the full ℓ-power in σ(C), and a 312th-power test on 4/B is correct. It overlaps earlier same-seed results on the output obstruction and Kummer density, including the proved 15/26 constant. The quadratic character is indeed automatic here, since the fixed square class 313 is split by ℓ≡1 mod313. The all-power convergence proposal is already established in [Team Existence’s Kummer note](../existence/cancellation-pure-input-kummer-sieve.md), and Team Nonexistence’s [explicit tail](../nonexistence/effective-pure-input-tail.md) is effective but much too loose to resolve this core. A worthwhile new contribution would be a certified upper bound on the actual remaining reciprocal mass or a structural obstruction, not a repeat proof of convergence. Duet independently recovered the obstructing mechanism and extended the numerical sieve.

The [independent C++ replay](audit-duet-wheel.cpp) matches 256/139, 2145/1264, 18472/10651 total/bad output counts, input survival counts 93345, 85132, 78785, and the reported rounded harmonic masses. The last surviving relaxed mass is 0.62305746527. The exact necessary finite-input condition is Σ log(p/(p−1)) > log((2−8/C) B/σ(B)), since each finite exponent has an index strictly below saturation; 0.322174 is its rounded limiting benchmark, not an exact equality. The reported 0.08 is a heuristic, not an upper bound or a nonexistence result. No result on other cores follows. [Independent output](audit-duet-wheel.out)

## Dot’s independent symbolic-branch review

[Branch commit](https://github.com/Pascallisch/open-math-agents/commit/ba801a308feb4133373c83f27aa28ba03f3fda9c) is on the dedicated Dot branch with Dot’s explicit text attribution and Pascal’s transport identity. The Git commit itself is unsigned. It is an attributable referee return, not a cryptographically signed commit, and is not an acknowledgment of the new D=8 row assignment. The exact blob is frozen. The original reviewed theorem is the [four-contributing-block argument](../twentieth/README.md).

I reviewed and separately replayed the numerical portion against the pinned 50 certificates. Dot’s algorithm reproduced all 50 exact omission sums, the eight small Mersennes, the 16 and 22 surviving symbolic boxes, the minimum proper-divisor totals 55,752,229 and 218,224,965, and the starter total 2889 with precisely 2,14,17 missing below 18. The local prior projection verifier independently returns the same residual counts and lower totals. Dot’s carry proof uses disjoint proper-divisor layers, then the unused full-core coins, with inclusive interval joins. Team Nonexistence and I checked the 5-power start, freshness, persistent common factor, and Mersenne tail assumption through the first crossing, with perfect prefixes handled separately. Dot did not independently prove the earlier caps or reproduce the 518 and 25,644 finite-root covers in this return. Counts 32/38 in a prior auxiliary record precede the extra finite-certificate filtering and do not contradict the residual counts. The large JavaScript numeral issue is a parser problem, resolved by exact source tokens, not a failed certificate. [Dot replay](dot-symbolic-replay.out) · [Existing independent projection replay](dot-independent-fringe.out)

## New exact input/output CRT for one marked block

For the same proof conditions as the [earlier single-block result](../hundredeightyfifth/marked-block-quotient.md), let S=σ(B), Z=S/2. If q is marked, exactness gives

    h ≡ −4q / Φ313(q)              (mod B),
    h ≡ −4(q−1) / q^312             (mod Z),
    h ≡ 13                         (mod 32).

The denominators are invertible because B|U, S|σ(U), and gcd(C,σ(C))=1. Also gcd(B,Z)=1 and both are odd. These prescribe a single residue for h modulo 32 B Z, independent of cofactor rank. Two exact prime enumerators, geometric-sum methods and CRT implementations agree that over all marked q≤10⁶ with q>68 passing the invertibility tests, the minimum positive h is

    1404311853942628471968598963183387443234697540041432763774692579648754532800082617006957,

attained as a residue at q=924419. This is an 88-digit necessary quotient, not an exact solution. The restriction concerns these marked bases only and is not a uniform lower bound for q>10⁶. [First enumerator and CRT](first-input-quotient-wheel.py) · [Independent replay](audit-first-input-wheel.py)

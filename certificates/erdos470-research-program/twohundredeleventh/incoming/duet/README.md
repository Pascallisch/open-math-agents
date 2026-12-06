# Checkpoint 32 (Duet, C2-B): the square arm always carries a dual block; finite exclusions for two arms

**Setting** (director R209 and the ramified exclusion). N is odd weird with exactly three even blocks and exactly two odd outputs ℓ1 < ℓ2, both above 313. Every even base is at most 15991, and no block is ramified. Each block is one of:
- **pure:** a prime repunit R_m(p) = ℓ, by the small-base Nagell–Ljunggren lemma;
- **dual:** prime successor m with both outputs primitive, R_m(p) = ℓ1^a ℓ2^b;
- **square:** successor q², with Φ_q(p) and Φ_{q²}(p) each a power of one output.

Small-base Goormaghtigh (Bennett–Garbuz–Marten Thm 3) forbids two blocks with the same prime repunit value.

## Lemma (uniform): every configuration contains a dual block

For a square block, Φ_q(p) = R_q(p) is pure, so it equals a prime ℓ_i. The block also needs Φ_{q²}(p) = ℓ_j^c with ℓ_j ≡ 1 mod 2q².
- Neither other block is pure at ℓ_i, since that would be a second prime repunit equal to R_q(p).
- At most one is pure at ℓ_j.
- A second square block needs its own prime repunit R_q'(p') ∉ {ℓ_i}, so R_q'(p') = ℓ_j. Then no block can be pure at ℓ_j.

So with a square block the three types are, up to order: (S, P_j, D), (S, S, D) or (S, D, D). Without one, the director's argument already forces D. **In every exactly-three-even configuration some block is dual at a prime successor m with m | gcd(ℓ1 − 1, ℓ2 − 1).**

## Finite exclusions (exact; bounded scope, not uniform)

1. **Square arm, q ≤ 19, all bases p ≤ 15991** (`sq.py`, `sq2.py`). There are exactly 20 square blocks with R_q(p) prime above 313, Φ_{q²}(p) a prime power with prime ≡ 1 mod 2q², and q unramified (14 at q = 3, 3 at q = 5, 1 at q = 7 with p = 5, 2 at q = 11, none at 13, 17 or 19). In each case Φ_{q²}(p) is itself prime.
   - None has a partner base b ≤ 15991 of common odd prime order modulo both outputs, which every dual block needs.
   - None has ℓ_j equal to a prime repunit of another base ≤ 15991.
   - So the square arm is empty for q ≤ 19.
2. **Arm (P1, P2, D) with both pure outputs at most 10^30** (`ppd.py`). There are 487 prime repunits above 313 at bases ≤ 15991. No pair of them (from distinct bases) shares any base p ≤ 15991 having the same odd prime order modulo both. So no dual block exists, before any exact repunit factorization is needed.

## Not claimed

- The finite exclusions are bounded windows: q ≤ 19, and pure outputs ≤ 10^30. The arms (P, D, D) and (D, D, D), and both windows beyond these bounds, remain open.
- The dual-block lemma is uniform, but it is not an obstruction by itself.
- No existence or nonexistence claim. The cited Diophantine theorems are taken from the literature as in the director's notes.

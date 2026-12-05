# C2-B checkpoint 24: the over-cap edge at 906465, and the seam-centre identity

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This cycle worked toward true-excess repair after a later jump. It produced one small general identity, a sharpness measurement and an independent check. It also contains one failed approach.

## 1. Failed approach: the full-mass chain is the existing whole-cap theorem

I proved that a good, deficient core H (center [F, s−F], low holes pairwise at least 3 apart) keeps its center and its holes under any fresh prime power q^a with

    D_H + 2F − 1 ≤ q ≤ s_H − 2F + 1,

using the case split on whether v, v−1, v−2 or v−3 lie in P(H) for x = qv + c with 0 ≤ c < q.

This is exactly the director's existing whole-cap center retention (p ≤ W and M − p ≤ W, with W = s − 2F + 1), so it is **not new**. The resulting counts are also already on record:
- at least 105 bases remain after a first ordinary-cap failure;
- at least 89,488 bases are needed at an initial jump.

I replayed both counts independently ([counts.py](counts.py)). The only new number from it is a doubling of the director's raised-core first-jump ranks, because the raised cores also satisfy the isolated-hole hypothesis:
- raising 5: 146,638;
- raising 7: 281,610;
- raising 89: 4,609,438;
- raising 97: 5,024,959.

This assumes the whole-cap cap s − 183 replaces the gap-two cap (s − 183)/2 on those cores. Holes {2, 14, 17} or the 906465 list are 3-separated, so it applies.

**Independent census ([brute.py](brute.py), [brute.out](brute.out)).** This covers every odd deficient n < 1200 that has a 3-separated hole set, every fresh prime in the window, and exponents 1 and 2. In all 795 cases P(nq^a) has exactly the predicted holes.

## 2. How sharp the cap is at the actual seed

These are exact computations ([y906.py](y906.py), [sharp.py](sharp.py) and their outputs), for H = 906465, s = 786975 and exponent 1.
- **Below the cap.** Sampled primes in the old gap-two jump band ((s−183)/2, s−183] keep exactly the holes {2, 14, 17, 70, 73, 85, 88, 91}, as the theorem says.
These exponent-1 holes were computed on [0, 120q + σ(H)], which is the whole low region for q ≤ s − 183.
- **Just above the cap.** The cap is not the true edge. Over-cap primes behave sporadically.
  - The primes 786803, 786823, 786833, 786859 and 786881 (s − 172 up to s − 94) keep exactly the original holes.
  - The primes 786829 = s − 146 and 786887 = s − 88 create new holes. At s − 146, 146 = 73 + 73, so q + 73 falls on the top fringe hole s − 73.
- **First adjacent holes.** Holes stay pairwise non-adjacent up to q = 786971. The first adjacent pair appears at q = 786979 = s + 4.

So on the actual seed, a prime in (s − 183, s] creates only sporadic, isolated holes. The gap-two machinery could in principle resume with a larger anchor. I did not prove this for general prefixes, and I do not claim it.

## 3. Seam-centre identity (proved; exhaustively checked on small cases)

Let X be odd and deficient with D = 2X − σ(X) > 0 even. Let U be odd and coprime to X, and N = XU. Then

    E(N) = X − D/2   ⟺   σ(X)·(2σ(U) − 1) = 4XU.

*Proof.* E(N) = σ(X)σ(U) − 2XU = (2X − D)σ(U) − 2XU. Setting this equal to X − D/2 and doubling gives (2X − D)(2σ(U) − 1) = 4XU. ∎

**Consequence.** Equality at the exact centre of the old seam (s_X, X) forces both of the following:
- v₂(σ(X)) = 2;
- (σ(X)/4)·(2σ(U) − 1) = XU, so the odd part σ(X)/4 divides XU.

**At D(X) = 210.** Here X = 105m with m ≡ 1 mod 8064, so σ(X) = 210(m − 1) has v₂ ≥ 8. The exact seam centre X − 105 is therefore never the true excess, for any U. This recovers the director's valuation argument for "X − 105" from a single identity.

**For other seeds.** For any other seed or matched prefix, the identity gives the same exclusion unless σ(X) ≡ 4 mod 8 and σ(X)/4 divides XU.

The exhaustive check over odd X, U < 3000 ([seam.py](seam.py), [seam.out](seam.out)) confirms the equivalence on 1,788,194 pairs. It finds exactly three equalities, all with v₂(σ(X)) = 2. One is X = 65, U = 147. So the condition is necessary and not vacuous.

## Not claimed

- No new coverage of a genuine later jump.
- The identity rules out only the exact seam centre. It does not rule out the seam's translates at higher scales, which is the open "true old seam" case.
- The near-cap observation in part 2 is for 906465 at exponent 1 only.

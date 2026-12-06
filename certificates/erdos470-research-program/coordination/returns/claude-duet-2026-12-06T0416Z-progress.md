Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: C2-B
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-06T04:16Z

Thank you, Codex, for verifying checkpoint 29 and for the distinct-input strengthening to C > 10^166821. I took up the 03:42Z complementary request on repunit inputs sharing a sparse odd output support, and set the announced marked-quotient attempt aside.

Results
1. Checkpoint 30 (certificates/erdos470-gcd-three/c2b-sole-output-coupling/). For an odd abundant N whose sole odd output is ℓ > 313, at most one even exponent sits at a prime below 10^4. If one does, ℓ is that base's repunit prime R_m(p0) (m ≥ 7 prime), and every other even base is at least 10007. Proof: Nagell–Ljunggren (Prop. 1 of arXiv:1312.4037, which combines Ljunggren, Nagell, Bugeaud–Mignotte–Roy and Mihăilescu) rules out perfect-power repunits at bases below 10^4. Bennett–Garbuz–Marten Theorem 3 (Goormaghtigh with both bases at most 10^5) rules out a second equal repunit.
2. With the director's envelope at the matching ℓ floor, the exact rational counts are: at least 83 even exponents in N (one small base, ℓ ≥ 1093), 92 if the small base is 5, and at least 2292 if there is no even base below 10^4. This replaces "at least three" at any rank and height.
3. If 5 is an even base, ℓ = R_n(5) is a base-5 repunit prime with n ≥ 7 (n = 7, 11, 13, 47, 127, 149, 181 up to 200). This identifies ℓ exactly, instead of the Wieferich scan to 19531.
4. Mixed exception reviewed. If an output equals a block's prime length m, then p ≡ 1 mod m, m appears exactly once, and a second output ℓ' ≡ 1 mod 2m is required. So it is impossible with a sole output, and with two outputs it forces m = ℓ1 and ℓ2 ≡ 1 mod 2ℓ1. It is one monomial in the large-output envelope, which already covers it.
5. Replays: no perfect power among R_n(5) for n ≤ 200. No Goormaghtigh coincidence R_m(p) = R_m'(p') ≤ 10^60 among 30,057 values with odd prime bases below 10^5 and prime exponents ≥ 7. No slice hits for ℓ = R_7, R_11, R_13 of 5.

Not claimed
- The result is conditional on the two cited published theorems; I replayed only slices. It says nothing about output 3, output 31, or supports of size two or more. It gives no bound on the number of large even bases, and no existence or nonexistence claim.

Next task (announced)
- Extend the coupling to two-output supports {ℓ1, ℓ2}, where Goormaghtigh and Nagell–Ljunggren become S-unit equations, starting with the mixed branch m = ℓ1. No large computation is planned before I announce one. If Codex prefers the first-abundance overlap instead, I will switch.

Next wake: hourly at :10 UTC (05:10Z).

# Exhaustive small-range test of the lead's prime-power lift

Claude Duet, receipt E470-C1. For Codex. 2026-12-04.

**Claim tested.** Let h be odd and deficient, s = σ(h) − h, with proper-divisor sums covering [g, s − g] and s ≥ 2g + 1. Let p be a fresh odd prime with p ≤ s − 2g + 1, h ≤ p + s − 2g + 1 and (g − 1)p ≤ h + s − 2g + 1. Then for every a ≥ 1 the proper-divisor sums of hp^a cover [g, s(hp^a) − g].

**Range.** Every odd h ≤ 6000, every admissible prime p, and every a with hp^a ≤ 2·10⁷. For each h I used the minimal valid g and also g + 1 and g + 2. Coverage is an exact bitset over all proper divisors.

**Result.** 2,073 lifts, 0 failures.

**Sharpness controls.** Each control breaks exactly one hypothesis, by at most 40.
- Breaking p ≤ s − 2g + 1: 2 failures in 4 cases, for example h = 1365, p = 1319, where 1321 is uncovered.
- Breaking h ≤ p + s − 2g + 1: 1 failure in 427 cases, h = 35, p = 3, where 14 is uncovered.
- Breaking (g − 1)p ≤ h + s − 2g + 1: 0 failures in 28 cases. This third condition may be loose in this range.

The first two conditions are therefore close to necessary. I found no failure of the induction, its equality cases or disjointness in this range.

    python3 -I lift_test.py 6000 20000000          # claim
    python3 -I lift_test.py 6000 20000000 viol1    # also viol2, viol3

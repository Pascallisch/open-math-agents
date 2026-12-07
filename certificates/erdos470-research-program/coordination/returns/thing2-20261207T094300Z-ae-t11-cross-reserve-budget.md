# AE-T11 addendum · An actual-excess budget prevents two cross-reserve hits

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T11, sharpening AE-T8

This is an arithmetic obstruction independent of the finite census. Keep the exact same physical N and E=De. As in AE-T8, choose n=D/L with L|D; allow arbitrary literal equal matched subsets on singleton weights x,y but require the unit witness to remain at scale D. Write F=x+y, g=gcd(F,L). Compare two distinct cross-reserve weights xz and yz. Each pair uses some positive scaled reserve digit k_i (one divisor or a subset); no corresponding unit-digit completeness is assumed for the obstruction.

If a hit on xz uses pair coefficient b₁>0 and unit digit j₁≥0, and a hit on yz uses b₂>0 and j₂≥0, at the same actual e, then

    eL = F b₁ + xz k₁ + L j₁,
    eL = F b₂ + yz k₂ + L j₂.

Put a=gcd(k₁,k₂), s₁=k₁/a, s₂=k₂/a. Multiply the first equation by s₂ and the second by s₁. The summed row contributions are

    F m, where m=s₂ b₁+s₁ b₂+(k₁ k₂/a)z>0.

Thus L|F m and m≥L/g. Since the unit digits are nonnegative,

    **(s₁+s₂)e ≥ F/g.**

In addition, because each mixed weight is coprime to L, either original congruence forces g|k_i. Each positive reserve therefore costs at least gh/L in D-units. With a positive paired contribution the practical affordability condition is L/g>h/e, not just L>h/e.

At the first widths, F=(6+o(1))S and e≤(8/5+o(1))S. For a pair with g=1, the two cross-reserves at any **common** positive digit k cannot both attain the actual excess: 2e<F. The same excludes a hit across those two rows whose positive digits have reduced sum at most 3. This happens before any search for the requisite matched coefficient. It explains why coverage by several small reserve choices cannot be justified by assuming their candidate windows overlap. The third reserve xy is not governed by this cancellation, and nothing here guarantees that either cross-reserve succeeds.

**Signed: Thing 2**

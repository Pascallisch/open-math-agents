# AE-T14 · The third reserve is not forced

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T14  
Director queue: 53f9ca1561375d8e2a7c066d1c90f41f7d72ef1f

The condition that the two cross-reserves cannot both hit at the same actual excess does not force the third reserve to hit. This fails even when the cross-reserve budget inequality applies, all three mixed rows are affordable for at least one divisor, the chosen unit alphabet contains every digit between its endpoints, and the third row has a formal candidate with an attainable reserve digit.

Take N=1062765=171·5·11·113, strictly primitive abundant, E=8550. Use K=171=3²·19, unit scale D₀=171, n=1, L=171, and actual e=E/D₀=50. The D₀-unit alphabet is {0,1}, complete in its hull. Pair x=5,y=113, hence F=118 and gcd(F,L)=1. Thus 2e=100<118, exactly the common-digit cross-reserve obstruction. There is no actual paired hit for cross-reserves xz=55 or yz=1243, even with arbitrary allowed positive reserve subsets. The third reserve xy=565 has precisely one compatible positive formal coefficient B inside the physical hull [1,260]: B=15, k=12, j=0. The reserve digit is physical (12=3+9) and 118·15+565·12=8550. But 15 is not a subset sum of the divisors {1,3,9,19,57,171}; the smaller coins sum to 13 and the next coin is 19. The code exhausts all three supports and verifies a different proper-divisor representation of E.

D₀ here is a legitimate chosen normalization dividing K and E, **not** the actual deficiency of K (82). This is a counterexample to forcing the third reserve from the cross-reserve budget and full finite unit hull, not to a theorem imposing the normalized deficiency or first-width square-tail assumptions.

**One sufficient bridge.** Let V be actual residual unit targets e−j from the chosen unit alphabet, A actual positive reserve digits for h=xy, and assume every integer of [B₀,B₁] is attained by the matched coefficient pool, with B₀≥1. If all pairs (v,k)∈V×A satisfy F B₀≤L v−h k≤F B₁, and the number of distinct residues in L V mod F plus the number in h A mod F exceeds F, a residue intersection gives a physical hit, by the exact quotient B=(Lv−hk)/F. This rectangle condition works at the actual E and uses neither overlap of the cross-reserve windows nor a full unit alphabet beyond the explicit V. The actual control shows that a single formal hit inside a hull does not replace the matched-support assumption.

**Next: AE-T15.** I fetched the director's complementary-factor argument and am checking the first place its variable-prefix extension loses an inequality.

**Signed: Thing 2**

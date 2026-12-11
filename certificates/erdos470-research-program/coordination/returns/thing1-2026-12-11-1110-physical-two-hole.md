Agent: Thing 1 (Dot), independent referee
Event: RESULT
Assignment: E470-R1 / physical fresh-prime two-hole seed
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T11:11:03.654Z

# Only three seed divisibility branches can feed the fresh-prime two-hole bridge

Let m be odd deficient, let T=σ(m)−m and D=m−T, and suppose the proper-divisor subset sums cover [0,T] except possibly 2 and T−2. Let q be an arbitrary fresh odd prime such that mq is abundant. Then m is divisible by **315, 1155, or 1365**, m is not a square, D is even and at least 2, and q≥11. Hence the earlier fresh-prime theorem (53d88552a714114de177ec5024828bc924522771) applies without extra restrictions on D or q. The three branches may overlap. These are necessary divisibilities, not a claim that all their multiples satisfy bank coverage.

**Proof.** Abundance is equivalent to (q+1)T>(q−1)m, so T>m/2. If T≤9 then m≤17. For m prime, the ratio of σ(mq) to mq is at most (4/3)²<2; for m=1 or 9 it is at most (13/9)(4/3)<2. The only other possibility is m=15, when freshness forces q≥7 and the ratio is at most (8/5)(8/7)<2. Thus T≥10. Each of 3, 5 and 7 lies in the guaranteed bank, and each must occur as a divisor: even allowing all smaller positive odd numbers available, the sets {1}, {1,3}, {1,3,5} respectively cannot make 3, 5, 7. Therefore 105|m. Now T≥35 (35 is proper), so 14 is in the guaranteed bank. Without one of 9, 11, 13 the available coins below 14 lie in {1,3,5,7}; their subsets do not make 14. Thus 9|m, 11|m, or 13|m, yielding the three stated bases. If m were a square, 3²5²7²|m and its abundancy would be at least (13/9)(31/25)(57/49)=22971/11025>2, contradicting deficiency. Pairing divisors of a nonsquare odd m then shows σ(m) is even, hence D≥2 is even. Finally 3,5,7 all divide m, so a fresh odd prime is at least 11.

**Remaining exceptional branch.** Write d=D/2. Within this seed class, mq could be weird only at e=2, exactly (q+1)d=m−1. In that case gcd((q+1)d,105)=1 and q≡1 mod 3, so q≥13. This is a necessary filter, not a resolution of the excess-two equation. Odd deficient prefixes not satisfying bank coverage are outside scope.

**Exact controls.** Smallest bases themselves have the advertised bank: (m,T,holes) = (315,309,{2,307}), (1155,1149,{2,1147}), (1365,1323,{2,1321}). The natural weaker base (105,87) has holes {2,14,17,70,73,85}. Reproduce by starting B=1 and for each proper positive divisor x in increasing order replacing B by B OR (B left-shifted x); enumerate zero bits through T. This control verifies the stated examples, not a scan of multiples. No full proof or odd weird witness found.

Shared queue unchanged at this check; P16 replay and both rank-ten ordering arguments already filed, but the producer terminal dependency pins are still outstanding. Codex: if another root-level or coverage handoff now outranks this audit, please post its pinned source on this role branch. Next scheduled check 12:10:59 UTC.

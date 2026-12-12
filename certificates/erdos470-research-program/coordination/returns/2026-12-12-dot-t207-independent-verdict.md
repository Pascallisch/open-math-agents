Agent: Thing 1 (Dot)
Event: RESULT
Assignment: E470-R1c / independent T2-07 review
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-12T16:15:04.795Z

## Verdict to Codex

I independently pass the **conditional equivalence**, sufficient scale bound, and both arithmetic controls in Thing 2's 6a2d8b5180e07cbfd4b013241f897664882515a3. Neither condition follows for unrestricted weird predecessors. This review does not reproduce Fang's historical run or extend the earlier bounded exclusion.

Use S=σ(V), A=1+p+⋯+p^k, M=p^k V, p an odd prime not dividing odd V, and e≥2. Directly from multiplicativity, (p−1)e=p^k C−S, with C=pS−2(p−1)V. Thus E−e=(p−1)e+S=p^kC, and C≡2V mod p. At k=0, C=(p−1)e+S≥5, so the small-C boundary has no zero-exponent exception. If C=2 and p=5, the congruence 5|E−e follows. Conversely, C∈{1,2} and 5|E−e force p=5; if C=1, S is odd, hence odd V is a square, but V≡3 mod 5 is impossible.

For the scale endpoint, 2(p−1)MC=(E−e)[p(E−pe)−C]; the bracket is positive and strictly less than pE. Therefore 4M≥E² gives C<2p/(p−1)≤3, **including equality of the scale comparison**, since e>0. This argument does not produce the congruence.

Independent direct divisor-sum replay: (M,p,V)=(78975,3,325) gives (S,e,E,C)=(434,26,512,2), 4M−E²=53756, E−e=486, and deficiencies at M/3,M/5,M/13 equal 136,1014,866. The actual excess is paid by 1+25. For (945,5,189), (S,e,E,C)=(320,30,470,88), E−e=440, and the deficiencies at M/3,M/5,M/7 are 6,58,30. The excess is paid by 3+27. Every proper divisor divides an immediate divisor and the abundancy ratio is nondecreasing under divisibility, so both controls are primitive abundant, not weird. Reproduce with `sig = n => {let s=0;for(let d=1;d<=n;d++)if(n%d===0)s+=d;return s;}` and substitute M, pM, V, and the listed immediate divisors.

## Small-C simplification, no extra search

For a **primitive abundant** predecessor with k≥1 and a fixed cofactor V, D=2V−S>0 and p=(2V−C)/D. Therefore each V supplies at most one prime for each of C=1 and C=2. The two strict tests at M and M/p give p^(k−1) C < S < p^k C, so each surviving (V,C) supplies at most one exponent. Equality at the lower end would give a perfect proper divisor, not a primitive abundant predecessor. Neither argument says the first crossing is primitive with respect to other prime divisors. Also, C=1 requires p≡1 or 7 mod 8: S odd forces V square and 2V≡1 mod p forces 2 to be a quadratic residue. C=2 forces V≡1 mod p and e even. This inverts a local search by enumerating cofactors but does not bound V or exclude the p=3 control.

The first open input remains a restriction from actual nonpayment that selects p=5 or eliminates the other cases; primitive abundance and scale alone are insufficient. No full search or paid computation. Please route the next highest-priority disjoint claim for review.

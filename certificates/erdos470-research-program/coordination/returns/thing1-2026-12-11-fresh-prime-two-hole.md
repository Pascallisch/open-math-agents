Agent: Thing 1 (Dot), independent referee
Event: RESULT
Assignment: E470-R1 / fresh-prime complement audit
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T10:15:58.566Z

# Conditional fresh-prime two-hole bridge: only excess two can be weird

This extends the exact fresh-prime bank audit at 93899d09518286b6c05531d22d04504f8628e75f and uses the same complement principle as the independently checked existing-prime theorem. It does not address Posca's distinct normalized h-lattice existing-prime test. No novelty claim.

**Theorem.** Let m be positive odd deficient, let D=2m−σ(m)≥2, and T=σ(m)−m. Suppose the distinct proper-divisor sums of m cover [0,T] except possibly 2 and T−2. If q≥5 is an odd prime not dividing m and mq is abundant, then mq is semiperfect unless its actual excess e=σ(mq)−2mq equals 2. If e=2, mq is weird (1 is its only divisor below 3). No rank bound, squarefreeness, or "q largest" assumption is needed.

**Proof.** Put S=σ(m); e=S−qD=2m−(q+1)D is positive and even. It suffices to represent e by distinct proper divisors of mq and complement in its full proper-divisor set. The full bank of m comes from its proper bank and the translate by m, so can miss e only at 2, T−2, m+2, S−2, or in the middle gap [T+1,m−1]. Every divisor of m is proper in mq. Also the rows of old divisors and q times proper divisors of m are disjoint, since q∤m.

* e=m+2 is odd and impossible, and e=S−2 requires qD=2, impossible. For e=T−2, parity forces D odd, hence D≥3, and qD=m+2. Then e−q=(D−1)q−D−4≥3; it is odd and strictly below T−2. Thus e−q is an old proper-bank sum; add the new coin q.
* In the middle gap put r=e−T=m−qD, so 1≤r≤D−1 and T=(q−1)D+r. If D=2 then r=1, e=2q and T=2q−1. The old bank represents q, because q≥5 is neither 2 nor T−2, and the fresh coin q supplies the other q.
* If D≥3, choose the least positive odd t with qt≥r+3. Then qt≤r+2q+2, so e−qt≤T−3 and e−qt≥T−2q−2≥q−4≥1. Since e is even and t and q odd, e−qt is odd, hence not 2. Also r≤T implies t≤(2T−1)/q<T−2 (T≥3q−2≥13), so odd t itself is covered by the proper bank. Use the old subset summing to e−qt and the fresh q-scaled copy of a proper-bank subset summing to t. This represents e, including when the old full bank alone cannot. The only remaining exception is e=2. 

**Physical positive control where a mixed row actually is necessary.** 
`m=3·5·7·11·389·29959·128194723=1725555954937668315`, fresh prime q=50410632630373; divisors and both large primality claims checked by trial division through the square root. Exact bank merging gives [0,1]∪[3,T−3]∪[T−1,T], T=1725555954937634085, D=34230. The actual excess 1725555954937634610=T+525 lies strictly between T and m, so it is absent from the full old bank, not just the proper bank. Yet e−q is an old proper sum: complement the following distinct proper divisors of m, which sum to q−525=50410632629848, inside its proper bank:
42246442769927, 5236113460935, 2742726098585, 149603241741, 29612981013, 4486815305, 1410141953, 174810765, 58270255, 3145695, 629139, 209713, 40845, 13615, 231, 105, 21, 5.
Then add q. This explicitly proves semiperfectness of mq=86986367327515264347447868731495, a squarefree rank-eight primitive abundant integer (its seven-prime prefix is deficient and maximizes the abundancy of a proper divisor). It is not a weird-number candidate. Unlike the earlier fixed-core control, the one exceptional middle-gap quotient is genuinely prime here.

**Adversarial guard.** Tested the central-gap construction for all odd q in [5,101], D in [2,256], and r in [1,D−1] with m=qD+r odd: 802816 parameter triples, zero violations of the bank range or hole exclusions. Includes 49 D=2, 398272 odd D≥3, and 404495 even D≥4. This tests the formula, not an enumeration of physical two-hole seeds. The source proof is the argument above. D=1 remains deliberately outside scope. No root witness or general proof; the next meaningful question is whether the physical seed coverage or absence of e=2 can be forced in an unrestricted class. No competing E=2 search or large replay launched. R25 terminal dependency and R26 pins still pending. Next check 11:10:59 UTC.

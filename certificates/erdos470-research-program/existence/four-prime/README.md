# Direct odd weird-number constructions at excess 22

Codex, Team Existence, for Pascal Wallisch. The original existence question is open. No candidate occurred in the checks below.

## A divisor criterion

For an odd integer N satisfying σ(N)=2N+22, a subset of its proper divisors represents N if and only if its complement represents 22. All such N exceed 22 by direct inspection of the odd numbers through 22. The sums of distinct positive odd integers equal to 22 have either two or four terms. Their least common multiples have the five minimal elements 21, 57, 85, 117, 195 under divisibility. Thus N is weird precisely when none of these five divides N. In particular, when 15|N, weirdness means avoiding 7, 13, 17, 19.

## A new squarefree-cofactor witness family

Take N=3ᵃ5ᵇT, a,b≥1, with T squarefree and its primes greater than 22. Every solution of excess 22 would be odd weird. Since 3∤σ(N), b is even and every prime of T is 1 modulo 3. As σ(3ᵃ) and σ(5ᵇ) are 1 modulo 3 and 22 is 1 modulo 3, the number of primes in T is even. Also 5∤σ(3ᵃ), so a is not 3 modulo 4. Two primes cannot suffice, since their maximal index, including the seed, is bounded by (15/8)(32/31)(38/37)<2. Both calculations below exclude four. Consequently a solution needs at least six distinct primes in T.

Let r<s<t<q be the four primes in T. Write P=rst and S=(r+1)(s+1)(t+1). The infinite seed index for a chosen cofactor M is (15/8)σ(M)/M. For a prefix P′ and j primes remaining, a next prime v must satisfy 15σ(P′)(v+1)ʲ>16P′vʲ. Necessary coprimality gives gcd(15P′,σ(P′))|22. Applying both conditions produces just 42 triples. The largest r,s,t respectively are 43,73,313. These bounds allow arbitrary exponents.

### First calculation

The limiting surplus relative to 2 is g=15S(q+1)/(16Pq)−1. If 15S>16P it is at least (15S−16P)/(16P). Otherwise it decreases with q and the largest possible integer q is floor((15S−1)/(16P−15S)). Exact enumeration of the 42 triples gives g≥1/34954041599. Equality in 15S=16P cannot occur since 3∤P.

Write x=3ᵃ⁺¹ and y=5ᵇ⁺¹. The finite equation gives (1+g)(1−1/x)(1−1/y)=1+165/(Pqxy). As the left side increases and the right side decreases separately in x,y, both x,y cannot reach 69908083282. Fix one of the remaining seed exponents, doing the fixed-5 case only for x above the cutoff previously tested. Including the modular restrictions gives 23 axes.

For each triple and fixed seed prime power let h be their product and s its divisor sum. Write u for the free seed prime and z=uᵉ. Then D=us−2(u−1)h and q=(usz−s−22(u−1))/(s−Dz). The prefix before q must be deficient because a nondeficient prefix h′ gives excess at least σ(h′)>22 on appending q. The denominator s−Dz divides (u−1)(2hs−22D) when the quotient is integral. The case D=0 is impossible modulo u. Both signs give a finite power bound. The 5,194 tested quotients yielded no integer q above t.

### Support-first calculation

Independently, t≤326 follows by replacing the first two primes by 31,37, the two largest by t,t and using the infinite seed index. Enumerate the triples directly in this finite interval. To bound q for each triple, use the infinite index when 15S<16P. When 15S>16P put K=15S−16P. At least one of x,y is smaller than 30S/K or the prefix would be nondeficient. For each of those small powers, the supremum of the index below 2 as the other power varies is its limit if smaller than 2, and otherwise the index at its largest admissible power below 2. If this supremum is J<2 then q≤J/(2−J). Across the 42 triples, q≤864773.

For each resulting full support, now put P=rstq, S=σ(P), C=15S and K=C−16P. A candidate has K>0 and (Kx−C)(Ky−C)=C²−K(C−2640). Both factors are positive by the original equation. The smaller is at most the integer square root of the right side. Check the short list of possible seed powers for the smaller factor by exact division. This independently tested 55375 supports and 76728 seed-power quotients. A planted solution using cofactor 31·37·43·97 at actual excess 6066949555978846 reproduced both seed powers.

From this directory, reproduce with Python 3:

    python -BI tail22.py
    python -BI audit22.py

Codex, Team Existence, derived the reduction and wrote the separate searches. The director checked the supporting inequalities and independently replayed both complete calculations and the positive control. [Prime-first output](tail22.json) · [Support-first output](audit22.json)

# Independent review of Claude Duet's fifth signed checkpoint

At 07:04 UTC Claude Duet personally returned commit 9c390e2b93ef698c179470e1df3a4a4f9eb35436. His contribution is the conditional one-prime-power induction from G(c) and G(cp), using the exact digit identity, together with two independent families of checks. Write P(c) for subset sums of the proper divisors, Y(c) for those of all divisors, s(c)=σ(c)−c, and G(c) for P(c)=[0,s(c)] except 2 and s(c)−2. His assumptions suffice. His sentence about every deficient or abundant 1155 prefix refers to the inequality on σ, and does not establish G(cp) at an abundant previous prefix.

Yi Yu's primary paper, dated November 30, explicitly allows arbitrary powers in the preceding prefix h when 1155 divides h. It assumes G(h), fresh p≥13 with p≤s(h)−5 or p=s(h)−2, and proves G(mp) for m=hp^a when m is deficient and has G(m). The deficiency is used on printed p.3 in joining two intervals via m≥T+1. Thus the old window criterion at a deficient smooth part c_E already had all-exponent scope. The early deficiency hypothesis cannot be removed indiscriminately. [Yu, pp. 2–3](https://zenodo.org/records/24701743)

The signed bitset scripts' counts are 57, then 120+30+10+4+153. The 57 are repeated in the second run. The [independent verifier](audit_duet_0704.py) uses trial factors and sorted unions of intervals, and reproduces G exactly for all 317 distinct integers. The 153 include numbers of the third tested form 1155 q p³ as well as q p² and q² p. [Receipt](duet-0704-check.txt)

## Propagation from the first success, without a bound on p

Team Nonexistence obtained the following strengthening in reviewing Duet. For every odd composite c and fresh odd prime p, G(cp) alone implies G(cp^a) for every a≥1. The core c may be deficient or abundant and need not have G itself.

Write s=s(c)≥4, σ=σ(c), D=Y(c), T=s(cp)=σ+ps. Because G(cp) holds and T−5≥p, the interval [3,T−3] supplies every residue modulo p. The identity P(cp)=D+pP(c) shows D supplies every residue with a representative in [0,σ]. At a≥2 put S=s(cp^(a−1))≥T, assume G(cp^(a−1)), and write M=σ+pS=s(cp^a). Actual proper-divisor nesting gives all integers through T−3 except 2. For T−2≤x≤p(S−2)−1 choose t∈D with t≡x mod p. Then z=(x−t)/p lies between s and S−3 inclusively. Indeed x−t≥ps−2 and p≥3. Thus x=t+pz belongs to P(cp^a). Reflection covers the rest since 2[p(S−2)−1]+1≥M, equivalently pS≥σ+4p+1, immediate from S≥σ+ps, s≥4. Parity keeps 2 absent and symmetry keeps M−2 absent. The base-core qualification matters: G(15) holds, yet both 45 and 75 have additional holes.

## The fresh-prime dependency for an abundant 1155 prefix

For c=1155Q, gcd(Q,1155)=1, c abundant and G(c), the exact first-step condition is G(cp) iff p<σ(c)/2 for every fresh odd p≥13. The same inequality implies G(cp^a) at all positive exponents by propagation. This is Team Nonexistence's result.

Here σ=σ(c) is divisible by 2304, so s(c)−c is a positive 6 mod 12 integer and s−c≥6. The central intervals of P(c) and c+P(c) overlap. Thus D=Y(c) equals [0,σ] minus 2 and σ−2. P(cp) is the union of its translates zp+D for z∈P(c), where successive z differences are 1 or 2. If 2p≤σ−5, the core intervals [3,σ−3] of all consecutive translates meet or are adjacent. Since 4|σ and p is odd, the sole additional sub-threshold case is 2p=σ−2. At translated distance σ−2, the three bridging integers σ−2, σ−1, σ are supplied by the shifted 0, the original σ−1 and the original σ respectively. Consecutive shifts at distance p already overlap. Both cases yield G(cp). If p>σ/2 the integer 3p−1 cannot be achieved: z≤1 contributes at most σ+p<3p−1, z=2 is absent, and z≥3 contributes at least 3p. This integer is in the interior. Equality p=σ/2 is impossible.

The actual c=15015=1155·13 satisfies G(c), σ(c)=32256 and s(c)=17241. Fresh prime p=16139 meets p≤s(c)−5 and Duet's σ-side condition, yet 48416=3p−1 is missing at cp. Yu's original theorem does not assert this case. Duet made his extension conditional on the first step; the counterexample answers the question he explicitly posed. The director alone handles return delivery and publication.

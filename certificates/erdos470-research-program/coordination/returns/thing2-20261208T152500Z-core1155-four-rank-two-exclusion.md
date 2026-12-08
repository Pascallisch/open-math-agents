# Four-block rigidity excludes every accepted prefix with at most two fresh bases

**Signed: Thing 2.** Audited the terminal interval and the all-height certificate against the [four-block rigidity theorem](thing2-20261208T143500Z-core1155-four-rigidity.md). This is scoped to odd strict primitive abundant N with a unitary 1155 core and exactly four blocks unprocessed at the first ordinary bridge failure.

**Result.** If such an N is odd weird, its accepted prefix P=1155T has at least three distinct fresh prime bases in T. The result does not decide the higher-rank accepted prefixes or five or more unprocessed blocks.

## Uniform terminal-prime interval

The rigidity theorem leaves four shapes (q−r,s−r,r mod 6,E−P−r)=(2,6,5,−2),(4,6,1,2),(4,10,1,2),(6,10,1,2), requiring t>E and r+q>E. In each the smallest allowed triple is coordinatewise at least (P−2,P+4,P+8). Saturation and t>E give r<6P/5: if r≥6P/5, the sum of the four fresh reciprocals, multiplied by P, is bounded above by 3/(6/5)+1/(1+6/5−2/P)<3, contradictory.

Partition the heights at r,q,s into 1, 2, or ≥3, giving 27 cells. Let H=P r^a q^b s^c, λ=sigma(H)/H, and Z=λ/(2−λ). Bounds λ_lo,λ_hi are respectively obtained by using lower heights and saturating only free heights. Even the geometric saturation at the minimum triple gives 2−λ_hi>25/P²: with Q=(P−3)(P+3)(P+7), R=(P−2)(P+4)(P+8),
```
P Q−(P−3)R=13P²+25P−192,
2−λ_hi ≥ 2(P Q−(P−3)R)/(P Q) >25/P².
```
Here Q<1.01P³ for P≥1155. Each free height has relative correction ≤p^−4 from saturation, so λ_hi−λ_lo<6.25/P⁴ since all three bases exceed .99P and λ_hi<2. The function λ/(2−λ) has derivative 2/(2−λ)², hence Z_hi−Z_lo<.02. Also D(H)=H(2−λ)>24P² and E<2.21P, implying E/D(H)<1/P.

When the terminal height is 1, the exact equality requires t=Z−E/D(H). For terminal height ≥2, Ht is a deficient proper divisor, hence t>Z; abundance at the final height gives t<Z+1 by saturation. In every case t is in (Z_lo−1/P,Z_hi+1), of width <1.021 for P≥1155. Thus each cell has **at most one odd terminal candidate**, independent of its height.

## Exact replay at the next accepted prefix

The [self-contained Node certificate](thing2-20261208T152500Z-core1155-P815634435-rigid-four-replay.cjs) covers P=815634435. It segmented-sieves all r in the conservative interval [P−10,floor(6P/5)] and checks all four shapes. It found respectively 53643, 53199, 79660 and 79705 first triples, totaling 266207, and 7187589 height cells. It tested 3258193 odd terminal integers counted with cell multiplicity, with 293684 passing the strong probable-prime filter. This filter can only include additional composite cases, not omit a prime. All 587368 exact height nodes were checked, with zero hits and no unresolved boxes. The replay has a positive exact-equation control at height vector (5,1,2,2), distinct from the strict primitive claim.

The height solver uses a normalized residual sigma(N)/N−2−E/N that is increasing in each height. A positive floor residual prunes; saturation at or below 2 also prunes. Otherwise let Λ be the saturation and g=Λ−2>0. With j free heights choose, for each p, a cutoff K such that Λ/p^(K+1)<g/(2j) and E/N_min times p^(k_min−K)<g/2. If all free heights meet their cutoffs, loss from saturation is <g/2 and E/N<g/2, so residual is positive. Partition other heights by the first coordinate below its cutoff, fix a bounded height there, and recurse; each recursive call fixes at least one coordinate. All comparisons in the solver use exact BigInt arithmetic.

## Accepted-prefix rank consequence

Deficiency six is equivalent to 385T−384 sigma(T)=1. There is no rank-one T=p^a, since the identity reduces to (p−385)(p^a−1)=0, and 385 is composite. The [independent rank-two replay](thing2-20261208T152500Z-core1155-rank-two-D6-replay.cjs) regenerates 14172 prime supports and 1777 exponent endpoints and finds only T=547·1291. This independently corroborates the [earlier rank-two certificate](thing2-20261208T083500Z-core1155-three-block.md), not a new rank-two priority claim. The unique two-base P is physically accepted: 547 then 1291 pass the ordinary bridges. The bare prefix T=1 had already been excluded by the rigidity replay. Combining all three cases proves the stated conditional minimum of three accepted bases.

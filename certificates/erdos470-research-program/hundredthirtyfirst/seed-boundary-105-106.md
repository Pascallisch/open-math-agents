# Recovering the first over-cap block at the 105- and 106-base boundary

December 5, 2026. Director; Team Nonexistence independently audited the row geometry and all-power continuation. This is a direct sufficient condition for the actual seed 906465, not a general odd-weird exclusion.

## Setting and arithmetic

Let X be a deficient odd unitary extension of 906465 that has retained the ordinary proper-divisor center [92,s−92] and isolated holes (distance at least three), where s=σ(X)−X. Assume D=2X−σ(X)=210. Then s=X−210, S=σ(X)=2X−210 and the center integer width is W=X−393. Write A for its actual proper sums and B=A∪(X+A) for its full sums. The maximum spacings of A and B are at most 2 and 210 respectively; the second bound uses the central gap from s to X.

The sorted remaining distinct odd primes are p=p₁<p₂<⋯<p_t, with arbitrary allowed powers. Assume t is 105 or 106 and that the first prime p exceeds the cap W. Any abundant completion must satisfy the strict saturation inequality
```
Σ 1/p_i > 105/X.
```
In particular p<tX/105. All these primes exceed 7 and are units modulo 210; at most 96 can occur in any interval of 393 consecutive integers, since each of the 48 unit classes occurs at most twice. Thus p₉₇−p≥393. All arithmetic below uses X≥906465.

If t=105, p<X and δ=X−p∈(0,393). Hence
```
p_max < Xp/(X−105δ) < (21/20)p
```
by bounding the first 104 reciprocals by 1/p. Select q=p₉₇, and put Δ=q−p. Then Δ≥393 and Δ+δ≤W.

If t=106, take q=p₂ and r=p₉₇. Then Δ_r≥393, with Δ_j=j−p for j=q,r. Bounding the first 96 reciprocals by 1/p gives
```
r/p < 10X/(105p−96X) ≤ 10X/(9X−41265) < 1.12.
```
Bounding the first 104 reciprocals by 1/p gives
```
p₁₀₅/p < 2X/(105p−104X) ≤ 2X/(X−41265) < 2.10.
```
Thus all but the last prime are less than (9/4)X. The selected bases lie in [0.99X,1.2X], and Δ_q+Δ_r≤W. The same scale enclosure is valid for the selected t=105 pair.

## Repairing the first ordinary rows

Use all old X divisors, the **proper** p-scaled X divisors, and independent bare prime coins from the companions. For a proper-X subset-sum coefficient i∈A, the p row gives offset ip. The full unscaled X row gives the old ordinary center with or without its full coin X. Thus each allowed offset gives an integer interval of width W.

**One companion (t=105).** Reserve the one bare q coin. For adjacent coefficients i,i+1, with i≥1, between offsets ip and (i+1)p insert (i−1)p+q if i−1 is present. Otherwise i−2 is present and insert (i−2)p+X+q. These split the gap into jumps bounded by W, since the offset from ip is respectively Δ or δ+Δ, both in [p−W,W]. If i+1 is missing, i−1 is present by isolated holes. Bridge the lower offsets at i and i+2 by offsets relative to ip
```
0, Δ, p+δ, p+Δ, 2p .
```
The available coins give these offsets with no duplication within any representation. The jumps are bounded by W because Δ≥393, δ<393 and Δ+δ≤W. At i=1 the previous zero digit is present. Consecutive allowed offsets from the first through the last therefore cover from p+92 through sp+s−92. Reflect in the total S+sp+q of these selected coins. The two covered intervals overlap (s p+s−92 ≥ X+q+91), giving radius F'=p+92 in the whole selected sumset.

**Two companions (t=106).** Reserve both bare q and r coins. For every integer 1≤i≤s use two offsets ip+a_i and ip+b_i as follows.
- If i is present, put a_i=0. Take b_i=Δ_r using (i−1)p+r if i−1 is present. Otherwise take b_i=Δ_q+Δ_r using (i−2)p+q+r; the preceding i−2 is present, and i=1 cannot require it.
- If i is missing, i≥2 and both i−1 and i−2 are present. Put a_i=Δ_q and b_i=Δ_q+Δ_r, using respectively (i−1)p+q and (i−2)p+q+r.

For each i also use the two translates by X. Since 393≤b_i−a_i≤W=X−393, the four offsets join: the gap between the middle offsets is X−(b_i−a_i)≤W. The intervals for successive i join as well, since a_(i+1)≤Δ_q≤b_i and p−X≤X/105<W. In particular the center reaches from p+92 through sp+s−92. Reflection in S+sp+q+r overlaps this interval and gives precisely the same radius F'=p+92. The four intervals per index use allowable subsets, not cumulative spending of a reserved coin.

## Completing the proper product and raising powers

Put C'=2F'−1<3X. The selected proper-coin center above has width at least p(s−2)>0.97X². For each companion j, insert the rest of the **full** j-scaled X divisor row after the already reserved bare j has been used. The maximum spacing of the full old X sums is ≤210. In increasing order of its divisor coins d_i this entails d_i≤210+Σ_{k<i}d_k (otherwise the two endpoints separate a larger subset-sum gap). Hence width ≥211j initially is enough to insert all remaining j-scaled coins despite omitting the bare j in the later pass. This bound holds since all selected primes are at most 1.2X. The unused full pX coin then also fits: already one full companion row contributes at least pS, while the deficit of the p proper row relative to pX is only 210p.

With two selected bases, after installing the 1,p,q full rows the width exceeds 2pq, so append the final **proper** pq row (spacing twice its scale). With three selected bases the width after 1,p,q,r full rows exceeds twice the largest pair scale (use S>1.99X and all bases between 0.99X and 1.2X). Append the three **proper** pair rows. Their combined volume s(pq+pr+qr)−C' exceeds X times the largest pair scale, so the corresponding three unused full-X coins fit. The resulting width is at least S(pq+pr+qr)−C', which exceeds 2pqr. Append the top proper pqr row. In both cases the result is the genuine proper divisor center of the selected product, with radius F'; only its new full top coin is excluded.

Now raise any selected base z by one exponent from a product Y=Xh whose selected exponents are all positive. The old width is at least sh−C' and C'/h<1. In the new exponent face, every nontop row is full and has scale at most zh/u, for u the smallest of the other selected bases. Each fits from the initial width, as 210 z/u<263<s−1. One of these rows has scale zh/v for a particular other selected base v, adding Szh/v. This makes the unused full old Y coin fit. After it is added, the width in units zh is at least S/z+S/v−C'/(zh)>2, so the new top proper row also fits. All earlier rows stay disjoint from the new face. This induction handles all selected exponents.

## Remaining factors and the possible last large prime

The grouped product contains the full X divisor set as proper divisors of its own. This supplies low maximum spacing at most 210 up to the new center (it spans through S, which is above F'), and reflection supplies the high fringe. The new proper sums therefore have max gap ≤210. Every subsequent prime w below (9/4)X fits at arbitrary exponents: the protected width is already much larger than 210w, successive properly scaled rows raise it by s(Y)w^j, and the unused full-Y coins fit after those rows since s(Y)w≥Y. The center radius and spacing persist (old low values are still available and the high end is their reflection).

If an abundant crossing has already occurred, its positive actual excess is a multiple of 210 and has 2-adic valuation one, since 256 divides σ(906465) and the number is odd. Below F', all such multiples are supplied by the full X divisor set except possibly X−105. Indeed the low proper center runs through X−302 and so covers the multiples up to X−315, while the upper old center starts at X+92 and covers all multiples from X+105 through this fringe. The only possible hole is X−105, whose valuation is at least seven by 2(X−105)=S. Thus every actual positive crossing excess is represented: from full X below F', or from the protected center otherwise. In the latter case the upper endpoint is automatic since the complement of the excess is the new number itself, larger than F'.

For t=105 this handles every remaining prime. For t=106, only the largest prime w may exceed (9/4)X. If the preceding folded Y is deficient, its D_Y/210 is an odd positive integer, since Y=906465U is unitary and 8633U−8064σ(U) is odd. When D_Y≥630, saturation wD_Y<2Y implies 210w<2Y/3, below the preserved width of Y because s(Y)/Y≥s/X and C'/Y is negligible (in fact <1/100). Hence the same max-gap fold handles w at any exponent.

When D_Y=210, use normalization by G=105. Put m=Y/105 and h₀=(X−105)/105. The normalized proper set contains everything in [0,m−2] except possibly h₀ and m−2−h₀: the full X sums cover all low multiples of 105 below F' except X−105 (now including X itself), the ordinary center handles the middle and reflection handles the high end. The two possible holes are widely separated. Saturation gives w<m, and since both m,w are odd the **singleton** Yw is already abundant with normalized excess e=2(m−w−1)>0. If e≤m−2, it avoids the reflected odd hole by parity and h₀ by the valuation-one condition. If e>m−2 then w<m/2. Set F_l=ceil(F'/105). The compressed center width m−2F_l−1 is at least 2m/3, since Y already contains the three huge selected prime blocks. Apply the [additive offset proof of the center cap](../hundredthirtieth/center-cap.md) in these normalized units to the last singleton. Its inputs are the exact normalized old proper subset sums and the independently available full coin m, not an assumption about divisor sums of the integer m. This produces a normalized center containing e (e>m−2 and the complementary distance is mw). Thus every power at w also inherits semiperfection.

## Consequence for 906465

The reciprocal-cap theorem excludes first failures with t≤104. The argument above excludes t=105 and t=106 when the actual first-failure deficit is 210. If an abundant odd unitary completion of 906465 had at most 110 fresh prime bases and were weird, its first cap failure would have a deficient prefix, D_X<3t≤330 and 210 dividing D_X, so D_X=210. It would leave t≥107 bases, so at most three bases are consumed. The independently replayed [rank≤3 exact-precursor obstruction](../hundredthirtieth/duet-rank3-uncapped.md) rules this out. Therefore all such completions are semiperfect, without any exponent or prime-size restriction. The new boundary repair also rules out first cap failures with D=210 and exactly 105 or 106 remaining bases at arbitrary total rank, regardless of how many earlier blocks have folded.

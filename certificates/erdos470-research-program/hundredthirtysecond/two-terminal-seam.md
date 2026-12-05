# Delete the old 210-gap before two arbitrary terminal prime powers

Director, December 5. This is a seed-specific theorem. The argument gives a transferable mechanism for eliminating a split between small and large terminal ratios. It is not a proof of Erdős 470(i).

## Setting and first grouping

Let X be an actual deficient odd unitary extension of 906465, with D(X)=210, proper divisor center [92,X−302], and the certified isolated proper-sum holes. Suppose the first over-cap prime p exceeds X−393 and there are 107 sorted fresh prime bases remaining, at arbitrary selected exponents. Assume the completion is abundant. The [107 geometry](../hundredthirtyfirst/next-two-terminal.md) is the audited two-companion construction of the preceding milestone with slightly widened constants. For q=p₂,r=p₉₇ the selected bases are in [.99X,1.26X], and p₁₀₅<3.21X. The inequalities r−p≥393, Δq+Δr<X−393 and p−X<X−393 make all old offset joins valid. The old interval completion, insertion of full coins, and power raising require only the following uniform margins: selected ratio <1.26/.99, width >.97X² before adding the companion full rows, S_X>1.99X, 1.99·3·.99/1.26²>2, and 2·1.99/1.26>2. In particular the opened root interval still has radius F=p+92, and its width dwarfs 210·3.21X. Every base besides the last two joins at arbitrary powers; every earlier abundant crossing is semiperfect by the fixed-radius excess argument.

Call the resulting deficient prefix Y, and its last two fresh bases P<Q. Put S=σ(Y), s=S−Y, W=s−2F+1. It has the center [F,s−F], contains the full X subset sums as proper-Y sums, and has max proper-sum spacing ≤210. The latter uses that the full old X sums are spaced at most 210, span through F, and can be reflected at s. All positive multiples of 210 below F are available except possibly X−105, whose valuation is at least seven. Every actual excess in this unitary family is divisible by 210 and has valuation one. The size bound Y≥X(.99X)³ gives W>.999Y and W≥630(F+D(Y)): for the second use D(Y)/Y≤210/X, and F≤1.02X+92. These size estimates also give m=Y/105≥6(F+210).

If 210P≤W, fold P at all powers with the max-gap row argument. Either an actual semiperfect divisor appears or the resulting larger deficient prefix satisfies the [one-terminal theorem](../hundredseventeenth/recovered-one-terminal.md) for Q. The same low, max-gap and size inequalities persist. If 210P>W, two-prime saturation gives D(Y)<4Y/P<840Y/W<843. As Y=906465V, D(Y)/210=8633V−8064σ(V) is coprime to 8064; thus D(Y)=210. Write m=Y/105≡1 mod8064. If P<m, its singleton is already abundant since E(YP)=210(m−P−1)>0; the one-terminal theorem makes it semiperfect. Neither P=m nor P=m−1 is possible (m is composite, m−1 even). Thus P=m+t with t positive even. Throughout,
```
D(YP^a)=210(1+t·σ(P^(a−1))),
Q < mP^a/(1+t·σ(P^(a−1))) < mP/t,
m<P<2m,       Q/P<m/2.
```

## Exact deficiency forces the missing old gap to split

Here Y=XU uses **exactly 105** selected and folded prime bases. Put K=X/105. From D(X)=D(Y)=210,
```
(K−1)σ(U)=KU−1,            1−1/I(U)=(U−1)/(KU−1).
```
If all 105 bases of U exceed X, each is ≥X+2. Geometric saturation and Bernoulli give
```
1−1/I(U) < 1−∏_{q|U}(1−1/q) ≤ 105/(X+2).
```
But the exact value on the preceding line is greater than 105/(X+2), equivalent to 2U>X−103. This trivial inequality holds since U>X. So p<X, with p>X−393. In particular there is a proper-Y sum strictly between X−210 and X. If p>X−210 use p itself. Otherwise add p to a proper-X sum in
```
[ max(92,X−209−p), X−1−p ].
```
This interval is nonempty (right endpoint ≥209), its left endpoint is ≤183, and it meets [92,X−302]. The p coin is fresh. The seam of the *full* X rows is the only gap of size 210 (all other gaps are ≤2). Inserting this new sum, then joining to the Y center and reflecting, proves that the **proper** Y set has no 210-gap. Its maximum spacing is at most 209. In the **full** Y set the only remaining possible 210-gap is therefore the central seam with right endpoint Y. Full and proper sets here are actual proper-divisor subsets, not fictitious lattice coins.

## Two terminal regimes

The existing [two-terminal grid proof](../hundredeighteenth/two-terminal-rows.md) applies when Q/P≤(X−210)/2. In that proof the small anchor W there is X here, and the recovered large predecessor M is Y. Its grouping lemma uses only the proper-X spacing two, its span X−210, proper-Y and full-Y spacing ≤210, and the initial width W≥2P (since P<2Y/105). The low-end requirement is met by the full old X set and the valuation-one rule above. Its ratio bound Q/P<m−1 is already automatic. This handles every comparable terminal pair.

Let Q/P>(X−210)/2. Then t<2m/(X−210). Set d=210(t+1), η=210P−(S−2F+1)=d+2F−1 and S_P=S(P+1). We have 0<η<P, because 209t+210+2F−1<m (use X≥906465, F≤m/6−210). Also P≤W and P≥210+2F−1. The earlier reserved-P argument can now be made with a **single** potentially missing window. For full divisors of Y except 1 let their subset set be B. The identity full(Y)=B∪(B+1) implies gap≤211 in B, and any 211-gap must have its right endpoint Y. For each y∈B use offset Py, the unscaled proper center, and the separate optional coins P,Y. Their interval [Py+F,Py+S+P−F] has integer width 211P−η (P and Y fold by the two preceding inequalities). These intervals cover [F,S_P−F] except possibly
```
J = PY + [F−η,F−1],
```
of width η<P. Hence [F+Q,S_P−F] is covered using the additional optional bare Q coin, as z and z−Q cannot both belong to J. The interval [F,F+Q) itself is already covered, since it is below J (Q<mP/2 with Y=105m). Low actual excess E<F is separately covered. No thin hypothetical old gap has been left here.

The truncation to seven exponent boxes from the same [two-terminal grid proof](../hundredeighteenth/two-terminal-rows.md) is independent of the ratio. In brief the fully saturated numerator m(P+Q−1)−PQ=m(m−1)−t(Q−m) is a positive multiple of four. Replacing saturation by (3,2) loses less than (m−1)PQ(P^(−4)+Q^(−3))<3/2. Holding a=1, b=1 or a=2, the single-axis saturated numerator is a positive even integer and replacing saturation by b=2, a=3 or b=3 respectively loses less than one, by the exact bounds there. Thus an abundant completion contains an abundant divisor in (1,1), (1,2), (2,1), (2,2), (3,1), (2,3), (3,2).

For (1,1), positive E=S_P−dQ≤S_P−F, so the new intervals cover E. For (1,2), if the singleton is nondeficient it has already been treated (including perfection). Otherwise T=2YP−dQ satisfies 210≤T≤d−210 when a higher power is abundant. The square excess E₂=T(Q+1)−d is >F+Q and S_P−E₂=(d−T)Q≥210Q. Our interval then represents E₂. Here d+F<Q follows from t<2m/(X−210), Q>P(X−210)/2 and F≤m/6.

All five remaining boxes have a≥2. Start with the interval [F+Q,S_P−F] formed using full 1,P rows and just the bare Q. Its width S_P−2Q−2F+1 exceeds 210Q by Q<mP/2 (use m≫F), so the residual sorted full-Q row coins fit. The initial interval is centered at radius G=F+Q in the sum of the full 1,P,Q rows, and has width at least SQ. The exact grid inequalities are
```
SQ≥210P²,       SQ+SP²≥210PQ,       SPQ≥210Q².
```
For the first use Q/P>(X−210)/2 and P<2m; for the second compare dQ and SP² using Q<mP/t; for the third Q/P<m/2. Process degrees below the top in increasing order, within each degree as follows.
```
(2,1):                  P²,PQ
(3,1):                  P²,PQ     / P³,P²Q
(2,2):                  P²,PQ,Q²  / P²Q,PQ²
(3,2):                  P²,PQ,Q²  / P³,P²Q,PQ²  / P³Q,P²Q²
(2,3):                  P²,PQ,Q²  / P²Q,PQ²,Q³  / P²Q²,PQ³
```
Each pair is covered by the first two inequalities scaled by its monomial parent (third inequality handles later same-degree Q rows). The table uses physical disjoint divisor coins. If H₀ is the total of the installed full lower rows and h=P^aQ^b, the interval [G,H₀−G] is available. For E=H₀−210h≥2G−1, fold the top proper-Y row and its resulting interval contains E (compare E to the proper total minus G, leaving Yh−G>0). For G≤E<2G−1 the lower interval already contains E, since H₀≥S(1+P+Q)>3G. For E<G the new one-window coverage above represents it. This completes both terminal regimes and arbitrary powers.

## Consequence and limit of the method

No first ordinary failure at D(X)=210 and exactly 107 unprocessed bases can give a weird extension. The previous arguments close t≤106. For an abundant odd unitary extension of 906465 with at most **111** fresh distinct bases, its first ordinary failure would force D(X)<3t≤333 and thus D(X)=210. With t≥108, at most three bases could have been used; their exact deficiency-210 precursor [has already been excluded at arbitrary powers](../hundredthirtieth/duet-rank3-uncapped.md).

The key new fact is a link between *exact multiplicative deficiency preservation* and *strict disappearance of an additive gap*. The precise 105 count is needed for this Bernoulli contradiction, not for the row operation. At larger remaining rank, a still-open target is another way to force a proper sum in the old seam or to rule out a true seam directly using the exact excess.

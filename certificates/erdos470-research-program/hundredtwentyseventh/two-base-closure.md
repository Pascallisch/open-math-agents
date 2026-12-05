# Arbitrary exponents in the certified two-base lattice branch

December 5, 2026. Director, with independent scrutiny by Team Nonexistence. The audit caught an invalid inference about mixed saturated limits when the actual exponent is two; the proof below uses that inference only when the requisite mixed divisor is present. This excludes a two-base branch, not all odd weird numbers.

Let `M` be deficient, odd, lattice-complete modulo `G=3` in the sense of the [lattice-fold theorem](../hundredtwentyfifth/lattice-fold.md). Assume `σ(M)` is even, `m=M/3≥9`, proper-sum holes have separation at least three, and the ordinary proper sums contain `[m−1,2m−4]` whenever the normalized deficiency is two. These hypotheses hold in the specified [certified initial-multiplier family](../hundredtwentysixth/lattice-seam-repair.md), where a retained ordinary center suffices for the last condition. Then **every abundant extension of `M` by two distinct fresh odd prime powers is semiperfect, at any positive exponents**.

If the first fresh base can soft fold, apply the old lattice-fold and one-block completion theorems. A perfect or semiperfect intermediate divisor also handles the extension by scaling. Otherwise the [two-base first-failure theorem](../hundredtwentyfifth/lattice-fold.md) gives normalized deficiency two and fresh `m<p<q`. Put `k=p−m≥2` even and `S=2m−2`. Full two-base saturation requires

```
q < m(p−1)/k < mp/2 + 1.
```

In fact `q<mp/2` since `k≥2`. Also `p≤2m−3`: if `p≥2m−1`, the same bound is at most `p+1`, impossible for distinct odd `q>p`. The singleton pair is either already semiperfect when abundant by the [seam repairs](../hundredtwentysixth/lattice-seam-repair.md), perfect, or strictly deficient. Assume it is strictly deficient. If only the larger prime repeats, the [larger-repeat theorem](../hundredtwentysixth/repeated-larger.md) gives semiperfection by exponent two. The rest of the proof handles the smaller repetition and both-repeat cases.

## A reusable ordinary interval in normalized units

The old full lattice sums are exactly `Y=[0,S]` minus `m−1`. The two independent rows at 1 and p give `B=Y+pY` with hulls `[0,L]` and `[mp,mp+L]`, isolated holes all congruent `m−1 mod p`, and `L=p(m−2)+S=mp−2k−2`, as in the [two-singleton seam analysis](../hundredtwentyfifth/two-singleton-seams.md). Add the independent full row `qY`. We claim the resulting `C=B+qY` contains the interval

```
[q,U],   U=(S−1)q+mp+L=(S−1)q+S(p+1).
```

For any consecutive allowed indices `i,j` of `Y`, the overlap of their first translated hulls is `[jq,iq+L]`. Its points are represented because the two isolated-hole residues differ by `(j−i)q` mod `p`, with `j−i=1` or 2. If `k≥4`, saturation ensures `L+1≥3q`. In detail, `L−3m(p−1)/4=[m²+3m−8+k(m−8)]/4>0`. As there are no successive doubled gaps in `Y`, consecutive pair overlaps meet or abut. Their union covers `[q,(S−1)q+L]`. The same coverage translated by `mp` comes from the second hulls. Those intervals meet or abut because `(S−2)q≥2k+1=mp−L−1`.

For `k=2`, let `δ=mp−2q`. Saturation gives `δ>m`; hence `L=2q+δ−6>2q`. In the same lower-hull pair-overlap union, only pairs touching the missing index `m−1` can have gaps. The two possible gaps are

```
[(m−1)q+δ−5,mq−1] and [mq+δ−5,(m+1)q−1],
```

interpreted as empty when their endpoints are inverted. The gaps of the second hull family are the same intervals translated by `mp=2q+δ`. They lie entirely after the original two gaps because `δ>m≥9`. The overall coverage range of the lower family reaches past both shifted gaps, since `(S−1)q+L−[mp+(m+1)q−1]=(m−4)q−5>0`. The upper family's range starts before the original gaps, since their first lower endpoint minus `mp+q` is also `(m−4)q−5`. So the union is again all of `[q,U]`.

We will reuse one other local repair. If an actual normalized excess `0<e<q` is not in `B`, then `q<L` places it in the first hull and `e=jp+m−1` with `j≥0` even. The saturation bound above gives `j<q/p<m/2`. For `j≥2` the two coefficients `3j±1` are in the old proper-sum hull, and one is represented by hole spacing. Both `p−3` and its old reflection `3(m−1)−p` are represented, since `p−3∈[m−1,2m−4]`. The identities

```
3e = p(3j+1)+[3(m−1)−p]
   = p(3j−1)+M+(p−3)
```

give a repair using disjoint old and p rows, with the unused full old coin in the second choice. For `j=0`, use coefficient 1 and the plus identity. This argument applies whenever the relevant number contains both old rows as proper divisors.

## Smaller prime repeated, larger prime singleton

Assume a p-power can become abundant with q fixed at exponent one. Set `r=q−m+1` and `τ=mq−rp`. Deficiency at the singleton and abundance at some p-power force `1≤τ≤r−1`. The normalized excess at exponent `j` on p equals `2τ(1+p+⋯+p^(j−1))−2r`. At the square call this `e₂`.

If `e₂≥q`, then `e₂≤2pq−2mp−2<U`: the difference of the right endpoint and that estimate is `(4m−2)p+2m−(2k+3)q>0`, since `q<m(p−1)/k` and `(2k+3)/k≤7/2`. So the interval in `C` suffices. If `0<e₂<q`, use the low repair above, and if `e₂=0`, the square is perfect. If `e₂<0`, `τ(p+1)<r` gives the cube excess `e₃<2rp`. Also `r<q<p²/2` and `τ≥1` imply `e₃>q`. The endpoint difference `U−2rp=(4m−4)p+2m−2−(2k+3)q` is positive: it is strictly greater than `(m/2−4)p+11m/2−2`. Thus the cube is semiperfect in the deficient-square case. The rows chosen in `C` are proper at both square and cube. Consequently any abundant mixed p-power case has a semiperfect divisor by exponent three.

## Both bases repeated and p exponent at least three

If the actual exponent on p is at least three and that on q at least two, any crossing with a mixed singleton base produces a proved semiperfect divisor within the available powers. We can therefore assume the saturation limits of `Mp^a q` and of `Mpq^b` are both at most two. In particular `q≥A=(m−1)p/k`. Equality is impossible since `k<p` and `p` prime would then force `p|q`. Full saturation gives `q<A+1`. Write `H=m(p−1)−kq`; then `1≤H≤k−1≤m−4`. The use of the p-mixed limit here is justified by availability of `p³`, and is not justified in the separate p-square case below.

The exact normalized excess at `Mp^a q^b` is

```
2 [ H p^a q^b − (m−1)(p^(a+1)+q^(b+1)−1) ] / [(p−1)(q−1)].
```

At `(a,b)=(3,2)` it is strictly greater than `q`: for `q∈[p+2,p²/2]`, the convex function `p⁴/q²+q` is less than `p²` (check the two endpoints, with `p≥11`). Therefore the bracket is greater than `(p−m+1)p²q²`. The same exact excess is strictly less than `S p² q` because

```
e₃₂ < 2H p² q · (p/(p−1)) · (q/(q−1)),
H (p/(p−1)) (q/(q−1)) ≤ (m−4)(1+1/(m+1))² < m−1.
```

The interval `[q,U]` in `C` now extends beyond `S p² q` using successive, disjoint rows:

1. `p²Y` fits since the starting interval length `U−q+1>(4m−6)p≥2p²`.
2. `pqY` fits since the length is now at least `S p²>2p q`.
3. `p³[0,m−2]` fits since its gap is `p³≤S p²`.
4. `p²qY` fits since the current length includes `S p q+(m−2)p³`, and `2p²q−Spq=2(k+1)pq<3m p²≤(m−2)p³`.

Each row denotes a normalized lattice-sum set in its own old divisor row. All are proper in `Mp³q²`, and no row repeats. The last row contributes a full span of `S p² q`. The exact excess is therefore represented at this abundant corner, and the actual number is semiperfect.

## Both bases repeated and p exponent two

Here `Mp²q` must itself be deficient; if it were perfect or abundant, a semiperfect divisor is already available. Let `R=kp+k+1`, so `Mp²` has normalized size `mp²` and deficit `2R`. The q-crossing window is `(mp²/R−1,mp²/R)`, so `τ₂=mp²−Rq` satisfies `1≤τ₂≤R−1`. Also `R<mp<(m−1)q<q²` using `p≤2m−3` and `q≥p+2`.

Start from `C`, then add independent rows `p²Y` and `pqY` as before. Next add `q²Y`: its gap is `2q²< S p q` by saturation, and the existing interval already has at least the latter length. We now cover `[q,S q²]`. All these rows are proper in `Mp²q²` and higher q-powers.

At the q-square the normalized excess is `e₂=2τ₂(q+1)−2R<2Rq<Sq²`. If it is at least q, the extended interval suffices. If it is positive but below q, the low repair applies; if zero, the square is perfect. If it is negative, the q-cube has `e₃=2τ₂(q²+q+1)−2R>q` because `q²>R`, and `e₃<2Rq` from `τ₂(q+1)<R`. The same interval therefore represents the cube excess. Semiperfection then propagates to any actually abundant extension.

The cases exhaust the first failed two-base branch. In a certified prime-power chain, a hypothetical odd weird completion must thus have at least three fresh bases still unprocessed at its first failed lattice fold. This conclusion does not claim that every odd integer admits a certified decomposition, nor exclude tails with three or more bases at their first failure.

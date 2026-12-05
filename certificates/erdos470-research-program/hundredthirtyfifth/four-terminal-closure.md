# Four arbitrary terminal powers after a recovered split prefix

Director and Team Nonexistence, independently checked. Deficiency matching is not required. This is conditional on a previously recovered center and a split old divisor-sum seam, not a proof that an arbitrary odd weird candidate has such a prefix.

## Background and cap

Use the [general certified seed and recovered-prefix assumptions](../hundredthirtythird/rank-free-seam-transfer.md). Thus X=GK, G≥5 odd, d=2G, K≡1 mod4, D(X)=d, X>max(100d,d²/2), proper-X sums A_X have spacing at most two and radius g≤G. A deficient actual unitary extension Y=XU has proper center radius F, width W=s(Y)−2F+1≥3d(F+D), D=D(Y), and the inherited low-end anchor coverage (F≤σ(X) or the earlier connector). Assume U contains a fresh prime below X, so the old full-X seam is split. The additive split argument applies even when D≠d; proper-Y gap δ is therefore ≤d−1. Let S=σ(Y), m=Y/G, k=D/d. The seed parity makes k a positive odd integer, and m≥6(F+kd). Also Λ=Y/W≤1+2/(3d). By the old valuation rule all actual positive excesses below F are represented.

A fresh P with dP≤W folds at every exponent: at step j the old center width is at least P^(j−1)W, so add the top proper-Y row (spacing δP^j), then the old full YP^(j−1) coin, whose weight fits after contributing P^j s(Y) since Ps(Y)≥Y. The resulting interval has radius F. Low sums and reflection preserve the split gap certificate, and the size inequality passes by D(YP^a)≤P^a D. Earlier abundance or perfection is semiperfect. Otherwise the problem has one fewer terminal prime, still on a split recovered prefix. The given two-terminal theorem is the first induction step.

At an over-cap event with r sorted remaining fresh powers and P their smallest base, saturation yields
```
k/m < Σ_(tail p)1/p,       P>W/d=m/(2Λ),      P<r m/k.
```
For r=3 this gives k∈{1,3,5}; for r=4, k∈{1,3,5,7}. The matched 3-tail case k=1 was already settled. We give a common proof for all higher k in both problems, then close matched four-tail.

## Comparable cluster and distant remainder

Assume W≥2P, S≥2P, s_X≥D and define C=min(s_X/2,S/D). If all remaining bases are at most CP, use the known comparable row grouping through the full final grid. Otherwise select the longest initial cluster of bases at most CP, with at least two bases, and let B be its actual prime-power product. The row grouping through all full lower rows of YB does not need abundance. It gives [F,H₀−F], with
```
H₀=S(σ(B)−B)=D B−D(YB).
```
If YB is nondeficient, the induction result for the smaller number of terminal primes (or perfection) gives semiperfection. Otherwise, if ℓ bases remain, their saturation and minimum >CP give
```
D(YB)/B < 2Yℓ/(CP).
```
Whenever D(YB)/B+(2F−1)/B ≤ D−δ, the lower rows have enough width for the top proper row of spacing δ B. This restores the same F, proper gap and low anchor coverage. The size inequality persists by D(YB)≤B D. The split certificate persists because the real fresh prime below X is still present. Apply the previously settled case for the remaining fewer bases.

For k≥3 and r∈{3,4}, P<4m/3 and W,S≥2P. Also s_X>99d>D and C≥6d−1>8. With Q the second base, kP/m<1+(r−1)P/Q gives Q/P<8 because k≥3 and Λ≤1+2/(3d). The longest cluster thus has at least two bases. At most two remain and
```
D(YB)/B < 4dΛ/C <1,             (2F−1)/B < 1/3 .
```
For the radius use B>P²>m²/(4Λ²) and 2F≤m/3. The gap saving D−δ≥2d+1 is ample. This closes the unmatched three-tail cases, and then every unmatched four-tail case. The same argument does not require δ≤d−1 in an unmatched over-cap cluster if δ≤d and the final theorem being applied does not require a split; the stated induction keeps the actual split to cover later exact matching without qualification.

## Matched four-tail, ordinary first-degree width

Now r=4 and k=1. If P<m, the old one-terminal theorem gives semiperfection of abundant YP. P=m is composite, so P=m+t with t≥2 even. Here W≥(G−1/3)m+d+1>4m>P. If η=d(t+1)+2F−1<P, the audited [reserved-P power fold](../hundredthirtyfourth/three-terminal-closure.md) applies under P≤W: its proof of center retention uses that inequality only. Then use the three-terminal split theorem just established, regardless of the new deficiency.

Suppose η≥P. Then t>2m/[3(d−1)]. Exact first-block deficiency is d(1+tΣ_{i<a}P^i). Saturating its other three terminal bases gives Q/P<3m/t<4.5(d−1)<C, since now C=min(s_X/2,m−1)≥6d−1. If W≥2P, the above cluster routine applies. In the distant-tail case the cluster has at least two bases and D(YB)/B<2d/C<1/2 (use P>m and at most two distant bases); its radius term <1/3 since B>m². The split gives at least one gap unit of saving. Restore the center and finish the remaining one or two bases.

## Exceptional initial width G=5 or G=7

If W<2P, then G∈{5,7}, P>W/2>7m/3 and P<4m. For the second and third bases Q,R,
```
1/m < 1/P+3/Q      ⇒ Q/P<9/4,
1/m < 2/P+2/R      ⇒ R/P<6.
```
They are within C. If G=7, P>10m/3 sharpens Q/P<9/7<W/P; the known reserved-bare-Q start works. For either G, if Q≤W, reserve Q and let shifts P A_X and P A_X+Q bridge each possible gap of 2P: Q≤W and 2P−Q<P<W.

It remains only G=5 and Q>W. Saturation then gives 1/m<1/P+3/W, hence W/P>W/m−3>5/3, so
```
3P−W < Q < P+W .
```
The lower bound uses Q>W>3P/2, the upper uses Q/P<9/4<1+W/P. For this actual seed 5 divides X and gap≤2 forces divisor 3 (without it both 2 and 3 are missing between 1 and the first larger proper sum). The small center radius g≤5 and the proper sums 0,1,3,4 imply that the only holes are 2 and its reflection s_X−2. Thus for every consecutive pair y,y+2 in A_X separated by a hole, y−1 belongs to A_X. Insert offset (y−1)P+Q between yP and (y+2)P: the two gaps are Q−P and 3P−Q, each ≤W. Finish by shifts (s_X−1)P+Q and s_X P+Q, with gaps Q−P and P. In all cases this joins shifts from 0 to P s_X+Q using only one optional bare Q and the proper-X P row.

Now fill Q times the proper-X divisors excluding 1, which have max subset-gap at most three (restore the omitted coin 1 to see this). Existing width at least P s_X>3Q suffices. Its installed Q s_X contribution allows the remaining full P row to fit, since Q s_X≥dP. The completed P row then gives SP≥dQ to finish the remaining full Q row. These are exactly the sorted residual-coin folds; the used P-anchor coins, optional bare Q, and Q-anchor coins are not reused. The old full Y coin fits, and the existing Q row gives SQ≥dR, so R joins. The fourth base, if within CP, also joins from its preceding full row. All higher degrees now use the ordinary comparable construction with P-parent, since S≥2P, and all included row ratios are ≤C. If the fourth base is distant, construct only the comparable first three, with B=P^aQ^bR^c, through the lower rows. If still deficient use D(YB)/B<d/C and the same one-gap-unit slack to restore the center and finish the last prime, exactly as above. This settles the remaining low-G case.

Every abundant completion by four distinct fresh prime powers is therefore semiperfect once the stated split recovered prefix exists. No rank cap is imposed on that prefix and both matched and unmatched deficiencies occur in the argument. The unproved global obligation remains to construct sufficient recovered coverage for a general hypothetical odd weird number, or handle unbounded separated tails absent the cluster bounds.

## Actual four-tail stress test

On the earlier genuine prefix Y=29169504045 over X=9405 use P=1426064657, Q=1944633617, R=3055852691, T=14260646570003. Here η≥P and P,Q,R form a comparable cluster but T/P>C. Even the largest-index singleton triple YPQR is deficient, by 209608397761516576110. The final actual excess is 494385626402169866756984670412740755670. The [exact 28-coin certificate](actual-four-control.py) checks primality, absolute divisibility, distinctness, and the exact sum. This is abundant semiperfect, not a weird witness.

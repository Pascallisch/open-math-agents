# No three terminal prime powers after a certified split matched prefix

Director; independently checked by Team Nonexistence. No bound on exponents, earlier grouped support, prime sizes, or final prime ratios. This is a conditional theorem about recovered prefixes, not a proof for all odd numbers.

## Hypotheses and one last prime at a time

Use the [general seed and recovered prefix assumptions](../hundredthirtythird/rank-free-seam-transfer.md) with actual X=GK, G odd ≥5, d=2G, K≡1 mod4, s_X=X−d>99d, and a nontrivial matched Y=XU with D(Y)=D(X)=d. Its actual proper center radius is F, proper total s(Y)=Y−d, width W=s(Y)−2F+1≥3d(F+d), root sum S=σ(Y)=2Y−d. Assume the old X seam actually splits, for example because U has a prime below X. The actual proper-Y gap is then at most d−1 and the only full-Y d-gap is the seam ending at Y. Old low excess coverage is as in the preceding theorem. Put m=Y/G, so m≥6(F+d).

Let P<Q<R be three fresh distinct odd primes with arbitrary positive exponents a,b,c. If their completion is abundant, saturated reciprocals give Σ 1/P_i>1/m. In particular P<3m. If P<m, YP itself is abundant (P,m odd, E=d(m−P−1)>0), and the previous one-terminal theorem applies. P=m is composite since m=(X/G)U; so assume P=m+t, t≥2 even. The first block always leaves positive deficiency
```
D_j=D(YP^j)=d(1+t Σ_{i<j}P^i).
```
Let C=min(s_X/2,m−1), which is >3d. General comparable grouping works on all three if R/P≤C and W≥2P (also S≥2P, since G≥5 and P<3m). We address both ways its hypotheses could fail.

## A near-threshold fresh block preserves the ordinary center at every power

Suppose W≥2P and η=d(t+1)+2F−1<P. At step a, use the proper center of YP^(a−1), and independently make the bare P^a and the old full YP^(a−1) coins optional. The first joins since the earlier width is ≥P^a, by P≤W and monotonicity of the index. The second joins since P^a≥D_(a−1)+2F−1. Indeed
```
(D_a+2F−1)/P^a = d t/(P−1) + [d(1−t/(P−1))+2F−1]/P^a < 1
```
at every a≥1: the positive bracket makes the expression decreasing, and the a=1 bound is η<P. For a=1, the earlier optional-full-coin inequality follows directly from d+2F−1<η<P.

In the new top P^a row, let y range over the full-Y subset sums omitting divisor 1. The genuine disjoint shifts P^a y append intervals, each of width (d+1)P^a−(D_a+2F−1), because σ(YP^(a−1))=dP^a−D_a. The sole gap that might fail to join is a coefficient d+1 gap ending at y=Y. Its possible uncovered window begins exactly at YP^a+F−(D_a+2F−1)=s(YP^a)−F+1. Thus every integer in the **proper** interval [F,s(YP^a)−F] is attained, as it is below the weight YP^a of the full top coin. The low certificate persists because old proper divisors remain proper; reflection restores the high edge and the proper gap remains ≤d−1.

Since D_a<P^a, the recovered size margin persists:
```
s(YP^a)−2F+1−3d(F+D_a)
 > (Y−3d−1)P^a−(3d+2)F+1 ≥ 0.
```
The last inequality follows from Y≥(3d+1)d+(3d+2)F−1, which is the old size hypothesis. Also D_a>d, so the prior **unmatched** two-terminal theorem excludes both remaining prime powers with no ratio or height restriction. All scale and optional-coin arguments are valid for arbitrary a.

## When the first block's window condition fails

Suppose W≥2P, η≥P, and R/P>C (otherwise all three are directly comparable). Then (d−1)t≥m−d−2F+1>2m/3. Saturate Q,R after the actual first block; D(YP^a)<4YP^a/Q and D(YP^a)≥d t P^(a−1). Hence
```
Q/P < 2m/t < 3(d−1) < C.
```
Put B=P^aQ^b. If YB is nondeficient, it is semiperfect by perfection or the preceding split-matched two-terminal theorem. Otherwise the same last-prime saturation gives
```
D(YB)/B < 2Y/R < d/C < 1/3.
```
The standard comparable construction on P,Q can be run through all full rows below the top, including the old full Y coin, irrespective of abundance. It yields [F,H₀−F], where its full lower-row total is exactly H₀=d B−D(YB). Since B>m² and 2F≤m/3, we have D(YB)+2F−1<B, so the width is greater than (d−1)B. This is enough to append the **proper** top Y row: the split reduced the actual gap to d−1. Thus radius F survives on YB. The old low divisors and reflection preserve the gap and low-excess certificate, and D(YB)<B gives the inherited width bound just as above. The [prior general one-terminal theorem](../hundredtwentieth/seed-transfer-and-comparable-blocks.md) treats R^c at all powers.

## Exceptional low-G initial width, with a different first-degree start

For G≥7, W≥(G−1/3)m+d+1>6m, so W≥2P. The only remaining case is G=5 and P>W/2. Here d=10 and W≥14m/3+11, so P>7m/3. Saturated reciprocals for the whole completion give both
```
1/m < 1/P+2/Q,             Q/P<2m/(P−m)<3/2,
1/m < 2/P+1/R,             R/P<m/(P−2m)<3.
```
Since P<3m, W/P>14/9>3/2. Thus Q<W and 2P−Q<W.

Start from the proper Y center and use the offsets P A_X and P A_X+Q, where A_X is the proper-X subset set, and reserve the bare Q once. The old A_X spacing at most two means every possible 2P gap is bridged by the translate Q, so all offsets join, growing the interval width to W+P s_X+Q. Append Q times all proper-X divisors except 1, using their maximum subset spacing at most 3 (restoring 1 fills at most one extra unit of each large gap). There is enough width since P s_X>3Q. This installs the complete proper-anchor Q row once. Its contribution Q s_X supplies outside width at least dP for the residual **full** P·Y row. After finishing that row, its total SP≥dQ supplies enough for the residual full Q·Y row. In both completions count the already used coins only once, via the sorted residual-coin lemma. Add the previously unused full-Y coin, and append the full R row since SQ≥dR. All these are disjoint. Then process the remaining degrees by the standard comparable construction: S≥2P gives the P-parent start, while R/P<3<C keeps the row ratios within bounds. At a positive actual excess the final proper row joins or the lower/low intervals represent the excess, exactly as in the existing comparable proof. This start does not require divisor 3.

All three terminal powers therefore produce semiperfection upon abundance in the stated recovered split-matched family. The reusable improvement is not a fixed-height search. The single potential gap in the temporary full sum set coincides with the next deficient seam, or, for a distant third base, the actual intermediate deficiency is smaller than the one-unit gap saving multiplied by its top scale. Neither argument proves that a general hypothetical odd weird number has a suitable matched recovered prefix.

## A genuinely lopsided exact three-terminal control

Use the verified recovered Y=29169504045 on X=9405, G=45, F=8, and fresh primes P=658211209, Q=42665949449, R=6582112090019. Here η=900000825≥P, and Q/P≤C<R/P for C=4657.5. The pair YPQ has positive deficiency 17639373690, so any pair of the three fresh singleton bases is deficient (P,Q maximize the index). The third base makes N abundant with exact excess 1638346275838051332350115799890. The supplied [exact control and 26 proper divisor coins](actual-lopsided-three.py) represent that excess, independently of the general proof. This tests the late distant third-base branch with no earlier abundant pair; it is semiperfect, not a witness.

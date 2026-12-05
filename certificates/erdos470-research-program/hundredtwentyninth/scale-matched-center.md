# A scale-matched ordinary center fold

December 5, 2026. Director generalized Team Existence's endpoint shift argument. Team Nonexistence independently audited the general offsets. This is an ordinary divisor-sum theorem, not a general odd-weird exclusion.

Suppose the proper divisor subset sums A of an odd M>1 contain [F,s−F], where s=σ(M)−M and F≥1. Suppose no two missing positions of [0,s] are within distance two. For any fresh odd prime p with
```
M/2 ≤ p ≤ min(M,s−2F+1),
```
the same ordinary center and hole-separation conditions hold after extension by p^a for every a≥1. In particular the process can be iterated whenever the required scale interval is met at the new core. The claim needs no deficiency assumption and no choice of lattice.

At step a, put h=p^(a−1), P=ph, X=Mh and u=σ(X)−X. By induction the proper sums of X have [F,u−F]. Its integer length is at least P because u≥sh and p≤s−2F+1. For each t∈A, shift this interval independently by tP using the new p^a row of proper M divisors; also shift by tP+X using the full old X coin. These are all proper-divisor subsets at the new stage. Its proper total is K=u+X+Ps.

When successive values of t are adjacent, their lower shifts join. The only other possibility is t followed by t+2, since a pair of adjacent missing values is ruled out. Here t≥1 because 0 and 1 occur, and t−1 also occurs since its distance from missing t+1 is two. To join the lower shifts, insert the two upper shifts at (t−1)P+X and tP+X. The gaps between the four starts are
```
X−P, P, 2P−X,
```
all in [0,P] by the lower and upper scale bounds. Thus all lower shifts form one continuous interval. At the top insert the upper shift at (s−1)P+X before sP+X: s−1 is a proper sum by complementation of 1, and the two gaps are X−P and P. This proves [F,K−F] in the new proper sums.

The low holes form a subset of the old low holes because every original proper divisor is still proper. By complementation the high holes satisfy the same spacing. They cannot interfere with the low holes because the new center has length at least P≥3. Consequently the two conditions can be carried through a chain, at any exponent of each admitted block.

## Three new bases under a larger old radius

Suppose d=2 on G=3, m=M/3≥9, and p<q<r are the three new bases at the first failed soft fold. If the first base p satisfies
```
3m/2 ≤ p ≤ 3m−6−2F+1,
```
apply the scale-matched fold to get actual ordinary center coverage on Mp^a. For G=3 lattice recovery, it is enough in addition that the original 3-lattice be complete: the new ordinary center represents all multiples of 3 in the center, the unscaled old multiples up to F−1 were already represented, and reflection covers the high edge. The upper bound requires s≥2F+2, ensuring that all needed low multiples were proper-M sums.

If the resulting prefix is deficient, use saturation of the p block and q,r to bound q<2m(p−1)/(p−m)−1≤4(p−1)−1. The recovered normalized proper sum is at least (m−2)p^a≥7p, so q soft-folds and the final prime r is handled at every exponent by the one-block lattice theorem. Earlier abundance or perfection would already be semiperfect. This improves the large-p recovery range beyond radius three but does not control missing pivots or arbitrary later scale separations.

# Independent audit: unrestricted-rank high-cluster fold

Auditor: First-abundance specialist. I checked `twohundredfourth/high-cluster-fold.md` as an additive theorem and checked its displayed cluster inequalities. I found no counterexample or endpoint/gap error. Application to the sole-3 family remains conditional on the cited starter, signed-deficiency and shifted-smooth facts; those prior results were not independently re-audited here.

## Tied seed and exact endpoints

Put h=s−g. For fixed t=x+y, where x,y∈[g,h] belong to the p and q rows, y runs through

    [max(g,t−h), min(h,t−g)].

For 2g+R≤t≤2h−R its endpoint difference is at least R. The unscaled z∈[g,h] contributes W consecutive integers; successive y values shift by d≤W. Thus the fixed-t interval has length at least W+dR≥q. As t increases, its left endpoint moves by p or q, so the fixed-t intervals join, including adjacency. The first left endpoint is a=p(2g+R)+dg+g; the last right endpoint is p(2h−R)+dh+h=(1+p+q)s−a. The boundary cases R=0 and R=h−g are covered, including a singleton t range.

The seed has already used the entire available sets of coins in rows 1,p,q as its pool; it is not necessary to add those rows again. Its length is (1+p+q)s−2a+1≥sb under 2a≤sb. Each remaining first-degree row is disjoint and joins by sb≥ΔM.

## One-swap propagation

For any degree-j multiplier w, 2≤j≤m, each of its j immediate degree-(j−1) predecessors is at least w/M. Each of the C(j,2)(m−j) terms formed by removing two of w's factors and inserting one outside factor is a distinct degree-(j−1) multiplier, disjoint from the immediate predecessors, and at least bw/M². Since M≥b and C(j,2)≥1,

    j/M + C(j,2)(m−j)b/M² ≥ mb/M².

This includes j=2, where equality in the purely combinatorial estimate is possible, and j=m, where there are no outside-factor terms. Moreover e_(j−1)≥mb for every 1≤j−1≤m−1. After all earlier degrees, the interval length is at least s e_(j−1)−2a≥(1−1/m)s e_(j−1), so it is at least (m−1)sbw/M²≥Δw. The complete next row therefore joins. The same argument works at arbitrary m and up to the top row, with no unstated finite-rank step.

After all proper-K rows, the interval length is sσ(P)+1−2a≥sP because σ(P)−P≥b and 2a≤sb. Each still-unused coin Kw, w|P and w<P, is at most KP/b≤sP; adding it preserves the interval. The added total is K(σ(P)−P), giving exactly [a,σ(KP)−KP−a]. Freshness makes all rows and missing coins disjoint.

## Cluster count and numerical conditions

For fixed j there is at most one 2^i3^j−1 in [b,2b], and for fixed i at most one j. Thus m≤1+log_3(2b+1)<log_2 b+3≤9b^(1/10). Combining m>21b/K with W>499K/500 yields W>2b^(9/10). With D=floor(b^(9/10)/2), all of 2D≤W and D≥b^(9/10)/3 hold at b≥55335.

If no pair has separation in [D,W], splitting at consecutive gaps >W gives clusters of span <D: otherwise the first displacement at least D has size <2D≤W. In a cluster, increasing i strictly decreases j. For successive terms, gcd(r+1,r'+1)≤|r−r'|<D, so the larger-i term divided by the gcd is 2^(i'−i)>b/D. Eleven terms would force 2^(i_max−i_min)>(b/D)^10≥1024b>2b+1. Hence each cluster has at most ten terms; at most 1+b/W clusters give m<10(1+b/W)<21b/K, a contradiction. This checks both equality boundaries D and W in the pair claim.

For the selected pair, q−W≤2b and d≥D give R≤2b/D+1. Moreover D≥32b/s: D>b^(9/10)/3, s>2b^(9/10), and b≥55335 implies (2/3)b^(4/5)>32. Thus R≤s/16+1≤s−2g. With g≤26 and s>499·55335/500, the displayed estimate 2a≤b(10g+4R)+2g≤sb follows. The estimate a≤b(5g+2)+g+12b^(11/10) follows from D≥b^(9/10)/3. Finally sb≥ΔM and (m−1)sb≥ΔM² follow from s>499K/500, b≥K, M≤2b, Δ≤3 and m−1>20b/K. The remaining condition s≥K/b is immediate from these same bounds.

The conclusion is therefore the stated low-excess compression E<a for this specific high factor-two sole-3 suffix, not a proof that such a low excess is impossible or that all spread-out suffixes are covered.

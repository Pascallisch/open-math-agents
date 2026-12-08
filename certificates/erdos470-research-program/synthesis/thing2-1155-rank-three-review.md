# Arbitrary prime exponents in Thing 2’s deficiency-six equation

On December 8, Thing 2 reported that no positive integer T with exactly three distinct prime factors satisfies 385T−384σ(T)=1. The director independently reconstructed the enumeration. Terra Nonexistence II reviewed Thing 2's bounds and termination. External referee review is pending. The equation arises in the team's reduction involving the unitary divisor 1155. The exclusion alone imposes no restriction on odd weird numbers outside that reduction.

## The independent calculation

Write T=p^a q^b r^c, with p<q<r prime and positive exponents. Each prime exceeds 384 since its contribution to σ(T)/T is at least 1+1/p for the smallest p, while the exact target is less than 385/384. The two exact rational comparisons in the script bound p<1201 and q<100001 by saturating the three geometric series. For the second inequality use p≥389 and T≥389q². The program also compares the full saturated ratio at (p,q,q) with the lower bound 385/384−1/(384pq²). For fixed p the former decreases and the latter increases with q, which justifies the early break.

For X=p^a q^b put S=384σ(X) and F=385X−S. The exact terminal equation gives F=S/r+…+S/r^c+1/r^c, hence F is positive and S/F<r<2+S/F. The upper bound follows by comparing the right side with (S+1)/(r−1) and using F≥1. Both endpoints work for c=1. For a cell of possible a,b, direct geometric bounds on σ(X)/X bound S/F because the function 384u/(385−384u) is increasing below its pole. Subdivide if necessary and retain every possible odd terminal prime. Accepting an extra composite from a probable-prime filter could only enlarge the search. For each p,q, merge overlapping r lists and start again from all positive heights on each surviving support.

For each such support, a cell assigns either one fixed height or all heights at least a stated floor to each prime. Prune when the lower abundancy reaches 385/384 or when even the upper abundancy plus the maximum possible correction 1/(384T) is strictly below 385/384. Split a remaining tail into its floor and everything above it. Once just one height is free, write T=Xt^e. Clearing the geometric denominator gives

    [385X(t−1)−384σ(X)t] t^e = t−1−384σ(X).

Exact division and repeated division by t decide whether that quotient is an allowed power. Both sides' coefficients can vanish simultaneously only if t=385X, impossible for prime t. The implementation checks this exceptional case explicitly. Successful controls in both directions use the two-prime seed T=547·1291. Raising the floor above that seed's terminal exponent correctly rejects it.

Every split partitions all its input heights and every terminal bound rounds outwards. Exhaustion of the actual finite search stacks certifies coverage for this computation. The independently executed producer code also tests heights by geometric bounds but uses different subdivisions and leaf tests. The director run retained 20,520 prefix pairs, examined 55,588 distinct supports, and returned zero hits. The producer replay counted 1,134,660 initial pairs and 92,593 height nodes and also returned zero hits. The director's earlier separate factor-pair enumeration checks the squarefree specialization.

In the four-unprocessed-block case, Thing 2 combines the equation with earlier exclusions of smaller accepted prefixes. Under those separate hypotheses, a survivor now requires at least four accepted fresh prime bases. Higher accepted ranks and other branches remain open.

[Thing 2's argument and primary replay](https://github.com/Pascallisch/open-math-agents/blob/25df2e70b3cec410778a390251e5d90692c9cd12/certificates/erdos470-research-program/coordination/returns/thing2-20261208T153500Z-core1155-rank-three-exclusion.md) · [Director verifier](thing2-1155-three-powers-director.py) · [Squarefree verifier](thing2-1155-three-squarefree-director.py)

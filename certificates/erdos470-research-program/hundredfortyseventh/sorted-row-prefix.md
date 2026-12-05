# Sorted-cost prefix certificate for an exterior cofactor

Let C>1 be odd, B>1 coprime to C, s=σ(C)−C, and suppose the subset sums of the proper divisors of C together with bare distinct fresh primes in V⊂{q:q|B} contain the symmetric interval [A,s+Σ_{q∈V}q−A]. Its integer width is L0=s+Σ_Vq−2A+1. Let Δ be the maximum gap in proper-C divisor subset sums, and Δ0 the maximum gap after removing coin 1 (Δ0=0 if that set is a singleton).

Build these disjoint blocks of still-unused proper divisors of N=CB:

* For every v|B, v>1, take all proper-C divisor coins scaled by v, omitting 1·v exactly when v∈V. Its cost and mass are respectively (Δ0v,(s−1)v) if v∈V, and (Δv,sv) otherwise.
* For every v|B, v<B, take the singleton coin Cv, of cost and mass Cv.

Sort the blocks by nondecreasing cost c1,...,ct, retaining their masses b1,...,bt. If

    c_i ≤ L0 + Σ_{h<i} b_h     for all i,                        (1)

then the proper-divisor subset sums of N contain [A,σ(N)−N−A]. Each block has coin-set subset-sum gaps at most its cost, so (1) ensures its shifts of the current interval join, increasing its width by the block's entire mass. The two block families and the initial seed partition all proper divisors: gcd(C,B)=1 makes the factorization of each coin unique, and the forbidden full divisor CB is the only omitted C-scaled coin. The final endpoint follows from reflecting the complete coin set.

Among *blockwise orders using this interval-width rule*, the sorted-cost order is optimal: if its next block does not fit then no remaining block fits; if any other block fits, the cheapest fits and contributes nonnegative width. The criterion is sufficient for the true divisor-sum problem, not necessary: partial block use or sums outside the certified interval could bridge a failed block. It makes no uniform adjacent-ratio assumption, handles all exponents, and allows a full-C coin to fund a later bridge. On a deficient output the verified full proper center can seed another stage; its new gaps and future seed must still be assessed.

As a positive actual control, C=15, B=7·11·13, V={7,11} gives seed [3,24], L0=22, Δ=2, Δ0=3. The sorted block rule passes every row. N=15015 has positive excess 2226, and the final center is [3,17238], representing that excess. This is strictly primitive: N is squarefree, and deleting its largest prime leaves 1155 with σ(1155)=2304<2310; deleting any smaller prime gives still smaller index. A second, more separated control uses B=7·11·383 with the same seed: the proper-C block at scale 383 has cost 766 and arrives with width 1144, and the final interval is [3,442368]. Here N=442365 has excess 6 and is strictly primitive by the same largest-prime deletion. Both controls are semiperfect. The latter has adjacent exterior-base ratio 383/11, exceeding the earlier uniform-ratio bound 1+(s−1)/(Δ+1)=11/3.
